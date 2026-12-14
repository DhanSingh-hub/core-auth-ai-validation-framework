# Full-run-11_Dec - a_toda_hora_global_debit (BR68 BUYPASS ATL105 A Toda Hora Global Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/a_toda_hora_global_debit](<../../../Full-run-11_Dec/a_toda_hora_global_debit>) - BR `a_toda_hora_global_debit` (BR68 BUYPASS ATL105 A Toda Hora Global Debit, build `full-atl105-ef08c39659`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

183 TCs (162 positive / 21 negative; 87 multi-step) · 306 test data files · 87 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 183; **status_reasons:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180 (of 183 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 183 of these test cases (status_reasons: `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180).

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

Rules on 100%: 306/306 test data files and 183/183 test cases evaluated by 142 rules; AI review: 35/35 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**16 defects** (13 test data · 3 test design · 0 BR / scenario) in 183 test cases and 306 test data files; High 8 · Medium 7 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>183</td><td>279</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>122</td><td>186</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>91</td><td>94</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>27</td><td>27</td></tr>
<tr><td>5</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>6</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>7</td><td><code>D-PRG-007</code> Transaction type not supported for debit card processing</td><td>Test design defect</td><td>High</td><td>3</td><td>0</td></tr>
<tr><td>8</td><td><code>D-PRG-008</code> Time-out reversal of a debit completion</td><td>Test design defect</td><td>High</td><td>3</td><td>0</td></tr>
<tr><td>9</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>99</td><td>111</td></tr>
<tr><td>10</td><td><code>D-LIF-019</code> Debit void or completion sends full card discretionary (track) data</td><td>Test data defect</td><td>Medium</td><td>30</td><td>33</td></tr>
<tr><td>11</td><td><code>D-LIF-008</code> Follow-up POS entry mode does not persist from the original transaction</td><td>Test data defect</td><td>Medium</td><td>10</td><td>11</td></tr>
<tr><td>12</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>13</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>14</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>15</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>16</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>6</td><td>0</td></tr>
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

**183 test cases · 279 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180<br>**Example:** **TC-019300**<br>**Test case IDs:** TC-019300..TC-019302, TC-019304..TC-019308, TC-019310..TC-019311, TC-019318..TC-019336, TC-019339, TC-019341..TC-019347, TC-019349..TC-019353, TC-019355..TC-019356, TC-019363..TC-019378, TC-019380..TC-019381, TC-019383..TC-019386, TC-019388..TC-019392, TC-019394..TC-019395, TC-019402..TC-019418, TC-019420..TC-019421, TC-019423..TC-019440, TC-019442..TC-019483, TC-019485..TC-019502, TC-019504..TC-019514, TC-019516..TC-019517<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-019300** (BR68_TS1_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019301 (BR68_TS1_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-019302 (BR68_TS1_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-019304 (BR68_TS1_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019305 (BR68_TS1_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-019306 (BR68_TS1_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-019307 (BR68_TS1_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019308 (BR68_TS1_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019310 (BR68_TS1_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019311 (BR68_TS1_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019318 (BR68_TS1_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019319 (BR68_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019320 (BR68_TS1_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019321 (BR68_TS1_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019322 (BR68_TS1_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019323 (BR68_TS1_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019324 (BR68_TS1_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-019325 (BR68_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019326 (BR68_TS1_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019327 (BR68_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019328 (BR68_TS1_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019329 (BR68_TS1_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019330 (BR68_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-019331 (BR68_TS1_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019332 (BR68_TS1_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019333 (BR68_TS1_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019334 (BR68_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019335 (BR68_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019336 (BR68_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019339 (BR68_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019341 (BR68_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019342 (BR68_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019343 (BR68_TS1_TC33) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019344 (BR68_TS1_TC34) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019345 (BR68_TS2_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019346 (BR68_TS2_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019347 (BR68_TS2_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019349 (BR68_TS2_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019350 (BR68_TS2_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-019351 (BR68_TS2_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-019352 (BR68_TS2_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019353 (BR68_TS2_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019355 (BR68_TS2_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019356 (BR68_TS2_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019363 (BR68_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019364 (BR68_TS2_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019365 (BR68_TS2_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019366 (BR68_TS2_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019367 (BR68_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019368 (BR68_TS2_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019369 (BR68_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019370 (BR68_TS2_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019371 (BR68_TS2_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019372 (BR68_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019373 (BR68_TS2_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019374 (BR68_TS2_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019375 (BR68_TS2_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019376 (BR68_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019377 (BR68_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019378 (BR68_TS2_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019380 (BR68_TS2_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019381 (BR68_TS2_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019383 (BR68_TS2_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019384 (BR68_TS3_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019385 (BR68_TS3_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019386 (BR68_TS3_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019388 (BR68_TS3_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019389 (BR68_TS3_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-019390 (BR68_TS3_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-019391 (BR68_TS3_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019392 (BR68_TS3_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019394 (BR68_TS3_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019395 (BR68_TS3_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019402 (BR68_TS3_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019403 (BR68_TS3_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019404 (BR68_TS3_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019405 (BR68_TS3_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019406 (BR68_TS3_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019407 (BR68_TS3_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019408 (BR68_TS3_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019409 (BR68_TS3_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019410 (BR68_TS3_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019411 (BR68_TS3_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019412 (BR68_TS3_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019413 (BR68_TS3_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019414 (BR68_TS3_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019415 (BR68_TS3_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019416 (BR68_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019417 (BR68_TS3_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019418 (BR68_TS3_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019420 (BR68_TS3_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019421 (BR68_TS3_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019423 (BR68_TS3_TC30) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019424 (BR68_TS4_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-019425 (BR68_TS4_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-019426 (BR68_TS4_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-019427 (BR68_TS4_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-019428 (BR68_TS4_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-019429 (BR68_TS4_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-019430 (BR68_TS4_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019431 (BR68_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019432 (BR68_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-019433 (BR68_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-019434 (BR68_TS4_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-019435 (BR68_TS4_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-019436 (BR68_TS4_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-019437 (BR68_TS4_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-019438 (BR68_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019439 (BR68_TS4_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-019440 (BR68_TS4_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-019442 (BR68_TS5_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-019443 (BR68_TS5_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019444 (BR68_TS5_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019445 (BR68_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-019446 (BR68_TS5_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-019447 (BR68_TS5_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-019448 (BR68_TS5_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019449 (BR68_TS5_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019450 (BR68_TS5_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-019451 (BR68_TS5_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-019452 (BR68_TS5_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-019453 (BR68_TS5_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019454 (BR68_TS5_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019455 (BR68_TS5_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019456 (BR68_TS5_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019457 (BR68_TS5_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019458 (BR68_TS5_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-019459 (BR68_TS5_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019460 (BR68_TS6_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-019461 (BR68_TS6_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019462 (BR68_TS6_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019463 (BR68_TS6_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-019464 (BR68_TS6_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-019465 (BR68_TS6_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-019466 (BR68_TS6_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019467 (BR68_TS6_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019468 (BR68_TS6_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-019469 (BR68_TS6_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-019470 (BR68_TS6_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-019471 (BR68_TS6_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019472 (BR68_TS6_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019473 (BR68_TS6_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019474 (BR68_TS6_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019475 (BR68_TS6_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019476 (BR68_TS6_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-019477 (BR68_TS6_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019478 (BR68_TS7_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019479 (BR68_TS7_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-019480 (BR68_TS7_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-019481 (BR68_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019482 (BR68_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019483 (BR68_TS7_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019485 (BR68_TS8_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019486 (BR68_TS8_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019487 (BR68_TS8_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019488 (BR68_TS8_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019489 (BR68_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019490 (BR68_TS8_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019491 (BR68_TS8_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019492 (BR68_TS9_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019493 (BR68_TS9_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019494 (BR68_TS9_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019495 (BR68_TS9_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019496 (BR68_TS9_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019497 (BR68_TS9_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019498 (BR68_TS9_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019499 (BR68_TS10_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019500 (BR68_TS10_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-019501 (BR68_TS10_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-019502 (BR68_TS10_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019504 (BR68_TS11_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019505 (BR68_TS11_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-019506 (BR68_TS11_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-019507 (BR68_TS11_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019508 (BR68_TS11_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019509 (BR68_TS12_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019510 (BR68_TS12_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-019511 (BR68_TS12_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-019512 (BR68_TS12_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019513 (BR68_TS12_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019514 (BR68_TS6_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm)<br>• TC-019516 (BR68_TS4_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-019517 (BR68_TS4_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-019300** (BR68_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019300.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019300.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",  // ❌ ACTUAL "165" → ✅ EXPECTED: 183  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "223598572866292410562742",
      "CardDiscretionaryBlockData": "226226130598469045391470187817904761254852353710858",
      "EncryptedPINBlockData": "8AEBA1010AF6EBF5B222324043E562E1A0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193001",
      "ApprovalNumber": "L3MPWO",
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-019300.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019300.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 279 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>132</code></td><td>150</td><td>1</td><td>TC-019517</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-019514</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>146</code></td><td>164</td><td>1</td><td>TC-019516</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>6</td><td>TC-019329 (step 2), TC-019371 (step 2), TC-019411 (step 2), TC-019435 (step 2), TC-019453 (step 2), TC-019471 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>14</td><td>TC-019499, TC-019500, TC-019501, TC-019502, TC-019504, TC-019505, TC-019506, TC-019507, TC-019508, TC-019509, TC-019510, TC-019511, TC-019512, TC-019513</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>9</td><td>TC-019327 (step 2), TC-019328 (step 2), TC-019369 (step 2), TC-019370 (step 2), TC-019409 (step 2), TC-019410 (step 2), TC-019434 (step 2), TC-019452 (step 2), TC-019470 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>247</td><td>TC-019300, TC-019301, TC-019302, TC-019304, TC-019305, TC-019306, TC-019307, TC-019308, TC-019310, TC-019311, TC-019318, TC-019319, TC-019320, TC-019321, TC-019322, TC-019323, TC-019324, TC-019325, TC-019325 (step 2), TC-019326, TC-019326 (step 2), TC-019327, TC-019328, TC-019329, TC-019330, TC-019330 (step 2), TC-019330 (step 3), TC-019331, TC-019331 (step 2), TC-019331 (step 3), TC-019332, TC-019332 (step 2), TC-019333, TC-019333 (step 2), TC-019333 (step 3), TC-019333 (step 4), TC-019334, TC-019334 (step 2), TC-019335, TC-019335 (step 2), TC-019336, TC-019339, TC-019341, TC-019342, TC-019343, TC-019344, TC-019345, TC-019346, TC-019347, TC-019349, TC-019350, TC-019351, TC-019352, TC-019353, TC-019355, TC-019356, TC-019363, TC-019364, TC-019365, TC-019366, TC-019367, TC-019367 (step 2), TC-019368, TC-019368 (step 2), TC-019369, TC-019370, TC-019371, TC-019372, TC-019372 (step 2), TC-019372 (step 3), TC-019373, TC-019373 (step 2), TC-019373 (step 3), TC-019374, TC-019374 (step 2), TC-019375, TC-019375 (step 2), TC-019375 (step 3), TC-019375 (step 4), TC-019376, TC-019376 (step 2), TC-019377, TC-019377 (step 2), TC-019378, TC-019380, TC-019381, TC-019383, TC-019384, TC-019385, TC-019386, TC-019388, TC-019389, TC-019390, TC-019391, TC-019392, TC-019394, TC-019395, TC-019402, TC-019403, TC-019404, TC-019405, TC-019406, TC-019407, TC-019407 (step 2), TC-019408, TC-019408 (step 2), TC-019409, TC-019410, TC-019411, TC-019412, TC-019412 (step 2), TC-019412 (step 3), TC-019413, TC-019413 (step 2), TC-019413 (step 3), TC-019414, TC-019414 (step 2), TC-019415, TC-019415 (step 2), TC-019415 (step 3), TC-019415 (step 4), TC-019416, TC-019416 (step 2), TC-019417, TC-019417 (step 2), TC-019418, TC-019420, TC-019421, TC-019423, TC-019424, TC-019425, TC-019426, TC-019427, TC-019428, TC-019428 (step 2), TC-019429, TC-019429 (step 2), TC-019430, TC-019430 (step 2), TC-019430 (step 3), TC-019431, TC-019431 (step 2), TC-019431 (step 3), TC-019432, TC-019432 (step 2), TC-019433, TC-019433 (step 2), TC-019434, TC-019435, TC-019436, TC-019436 (step 2), TC-019436 (step 3), TC-019437, TC-019437 (step 2), TC-019438, TC-019438 (step 2), TC-019439, TC-019440, TC-019440 (step 2), TC-019442, TC-019443, TC-019444, TC-019445, TC-019446, TC-019446 (step 2), TC-019447, TC-019447 (step 2), TC-019448, TC-019448 (step 2), TC-019448 (step 3), TC-019449, TC-019449 (step 2), TC-019449 (step 3), TC-019450, TC-019450 (step 2), TC-019451, TC-019451 (step 2), TC-019452, TC-019453, TC-019454, TC-019454 (step 2), TC-019454 (step 3), TC-019455, TC-019455 (step 2), TC-019456, TC-019456 (step 2), TC-019457, TC-019458, TC-019458 (step 2), TC-019459, TC-019460, TC-019461, TC-019462, TC-019463, TC-019464, TC-019464 (step 2), TC-019465, TC-019465 (step 2), TC-019466, TC-019466 (step 2), TC-019466 (step 3), TC-019467, TC-019467 (step 2), TC-019467 (step 3), TC-019468, TC-019468 (step 2), TC-019469, TC-019469 (step 2), TC-019470, TC-019471, TC-019472, TC-019472 (step 2), TC-019472 (step 3), TC-019473, TC-019473 (step 2), TC-019474, TC-019474 (step 2), TC-019475, TC-019476, TC-019476 (step 2), TC-019477, TC-019478, TC-019479, TC-019480, TC-019481, TC-019481 (step 2), TC-019482, TC-019482 (step 2), TC-019483, TC-019485, TC-019486, TC-019487, TC-019488, TC-019488 (step 2), TC-019489, TC-019489 (step 2), TC-019490, TC-019491, TC-019492, TC-019493, TC-019494, TC-019495, TC-019495 (step 2), TC-019496, TC-019496 (step 2), TC-019497, TC-019498</td></tr></tbody></table>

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

**122 test cases · 186 test data files** (109 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 122 · `needs_client_input` 67 · `requires_review` 120<br>**Example:** **TC-019300**<br>**Test case IDs:** TC-019300..TC-019302, TC-019304..TC-019308, TC-019310..TC-019311, TC-019318..TC-019336, TC-019339, TC-019341..TC-019347, TC-019349..TC-019353, TC-019355..TC-019356, TC-019363..TC-019378, TC-019380..TC-019381, TC-019383, TC-019424..TC-019440, TC-019442..TC-019459, TC-019478..TC-019483, TC-019485..TC-019491, TC-019499..TC-019502, TC-019504..TC-019508, TC-019516..TC-019517<br>

<details><summary>All 122 test cases (ID - name)</summary>

• **TC-019300** (BR68_TS1_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019301 (BR68_TS1_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-019302 (BR68_TS1_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-019304 (BR68_TS1_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019305 (BR68_TS1_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-019306 (BR68_TS1_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-019307 (BR68_TS1_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019308 (BR68_TS1_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019310 (BR68_TS1_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019311 (BR68_TS1_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019318 (BR68_TS1_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019319 (BR68_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019320 (BR68_TS1_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019321 (BR68_TS1_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019322 (BR68_TS1_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019323 (BR68_TS1_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019324 (BR68_TS1_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-019325 (BR68_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019326 (BR68_TS1_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019327 (BR68_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019328 (BR68_TS1_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019329 (BR68_TS1_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019330 (BR68_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-019331 (BR68_TS1_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019332 (BR68_TS1_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019333 (BR68_TS1_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019334 (BR68_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019335 (BR68_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019336 (BR68_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019339 (BR68_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019341 (BR68_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019342 (BR68_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019343 (BR68_TS1_TC33) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019344 (BR68_TS1_TC34) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019345 (BR68_TS2_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019346 (BR68_TS2_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019347 (BR68_TS2_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019349 (BR68_TS2_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019350 (BR68_TS2_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-019351 (BR68_TS2_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-019352 (BR68_TS2_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019353 (BR68_TS2_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019355 (BR68_TS2_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019356 (BR68_TS2_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019363 (BR68_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019364 (BR68_TS2_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019365 (BR68_TS2_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019366 (BR68_TS2_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019367 (BR68_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019368 (BR68_TS2_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019369 (BR68_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019370 (BR68_TS2_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019371 (BR68_TS2_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019372 (BR68_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019373 (BR68_TS2_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019374 (BR68_TS2_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019375 (BR68_TS2_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019376 (BR68_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019377 (BR68_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019378 (BR68_TS2_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019380 (BR68_TS2_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019381 (BR68_TS2_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019383 (BR68_TS2_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019424 (BR68_TS4_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-019425 (BR68_TS4_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-019426 (BR68_TS4_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-019427 (BR68_TS4_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-019428 (BR68_TS4_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-019429 (BR68_TS4_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-019430 (BR68_TS4_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019431 (BR68_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019432 (BR68_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-019433 (BR68_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-019434 (BR68_TS4_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-019435 (BR68_TS4_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-019436 (BR68_TS4_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-019437 (BR68_TS4_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-019438 (BR68_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019439 (BR68_TS4_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-019440 (BR68_TS4_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-019442 (BR68_TS5_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-019443 (BR68_TS5_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019444 (BR68_TS5_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019445 (BR68_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-019446 (BR68_TS5_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-019447 (BR68_TS5_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-019448 (BR68_TS5_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019449 (BR68_TS5_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019450 (BR68_TS5_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-019451 (BR68_TS5_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-019452 (BR68_TS5_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-019453 (BR68_TS5_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019454 (BR68_TS5_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019455 (BR68_TS5_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019456 (BR68_TS5_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019457 (BR68_TS5_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019458 (BR68_TS5_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-019459 (BR68_TS5_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019478 (BR68_TS7_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019479 (BR68_TS7_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-019480 (BR68_TS7_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-019481 (BR68_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019482 (BR68_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019483 (BR68_TS7_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019485 (BR68_TS8_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019486 (BR68_TS8_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019487 (BR68_TS8_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019488 (BR68_TS8_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019489 (BR68_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019490 (BR68_TS8_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019491 (BR68_TS8_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019499 (BR68_TS10_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019500 (BR68_TS10_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-019501 (BR68_TS10_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-019502 (BR68_TS10_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019504 (BR68_TS11_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019505 (BR68_TS11_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-019506 (BR68_TS11_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-019507 (BR68_TS11_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019508 (BR68_TS11_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019516 (BR68_TS4_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-019517 (BR68_TS4_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-019300** (BR68_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019300.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019300.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "223598572866292410562742",
      "CardDiscretionaryBlockData": "226226130598469045391470187817904761254852353710858",  // ❌ ACTUAL "226226130598469045391470187817904761254852353710858" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "8AEBA1010AF6EBF5B222324043E562E1A0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193001",
      "ApprovalNumber": "L3MPWO",
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `226226130598469045391470187817904761254852353710858` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-019300.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019300.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 186 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>035695708902414219163142055767085779261087173844502</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019436, TC-019436 (step 2), TC-019436 (step 3)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>054623324804045038909842547037130689104835189037856</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019438, TC-019438 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>067776543487941342231992352171274913628347410284921</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019486</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>073006060708313159793805743566470792880659076753337</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019372, TC-019372 (step 2), TC-019372 (step 3)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>084395164376053181694566970032333391621137227456889</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019507</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>085085315975680511317202405589167191539550114330658</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019488, TC-019488 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>103324456061078832125707708168573220327690297958812</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019302</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>118788382777274017844587743192245030676787213316646</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019499</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>120955590248526480259173139536033702303947048796827</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019483</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>133406032168670701107400446818033773135166296953700</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019347</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>134560439555087662797610963102891192471467897802457</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019443</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>146510172916322613428774336917772563196080154118153</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019431, TC-019431 (step 2), TC-019431 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>160810780941717512564605253887713341835497713843900</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019301</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>163627012412473549473604838454338547732005320120354</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019426</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>166346560561162092540052334788248879198715702401608</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-019345, TC-019349, TC-019350, TC-019351, TC-019352, TC-019353, TC-019355, TC-019356, TC-019363, TC-019364, TC-019365, TC-019366, TC-019380, TC-019381, TC-019383</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>169565769192870464012276889938197943899855780044653</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019440, TC-019440 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>180579160606524595126677104099471580477049247839498</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019453 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>180716835156052941259842124555044755372196130963883</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019425</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>188523763924227750563704810213590257794135886588770</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019502</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>193194935449566750381444812704843316091287489044724</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019457</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>209726745625769910809270379009660500196493280227448</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019370, TC-019370 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>225349352728834131490981647993318137712652921886353</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019369, TC-019369 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>226226130598469045391470187817904761254852353710858</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>17</td><td>TC-019300, TC-019304, TC-019305, TC-019306, TC-019307, TC-019308, TC-019310, TC-019311, TC-019318, TC-019319, TC-019320, TC-019321, TC-019322, TC-019323, TC-019324, TC-019339, TC-019341</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>241231898100193374925380405834011405297758468270342</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019374, TC-019374 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>242170672093658882099499893353681447929089684347650</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019377, TC-019377 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>256500927012281928911059763498925840977488641478010</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019371 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>258375818303651817655264605086483114192606465774018</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019429, TC-019429 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>266960202140072376897299018314481462135582567741708</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019424, TC-019427</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>310711572558345736349121949488712493624917032174493</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019501</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>320552237530459901064553935001344063384509318864927</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019344</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>320605548167770243131675661329137670983541612195114</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019487</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>322162548941726648017926747346237557298939214964946</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019453</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>340655434288809146007612311389955981184565844017033</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019516</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341230364095205688475289834216853560346853767711876</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019334, TC-019334 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>364595464724127930412705714818405800175814137599098</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019333, TC-019333 (step 2), TC-019333 (step 3), TC-019333 (step 4)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>384623884558421401957045423170541556164340379700250</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019485, TC-019491</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>403211220821713636011823284709060530901730641357867</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019452, TC-019452 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>406942554296370671810930083612245556370497245013071</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019378</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>441367076249569092945054232590817770570626338530633</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019327, TC-019327 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>463783067381979248122862048413675076076244995945529</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019439</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>467378177231783561311888250089025891660451974524739</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019478</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>468071556045989412232250796532250951960259778189943</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019490</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>485764672177057866663235855223030982451185921324249</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019449, TC-019449 (step 2), TC-019449 (step 3)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>493835422345396989524211477154307461321485999672628</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019450, TC-019450 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>502877449476155384330253892990180919595855123535228</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019505</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>519148423836670444115102869506711096314885259282505</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019346</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>520518968799099759302797098297481764853520498682374</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019435</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>534591883343202875875662156289171671212759851806061</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019336</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>537870589295569393779668080130067618682112534462849</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019455, TC-019455 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>541202479968943720718554021163012816053107256430868</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019329 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>544851417122162361810208100480305280531432322242274</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019480</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>555684476060733237630903634082719238017260691841721</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019506</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>567834905196165683606741168392587952314793287164765</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019332, TC-019332 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>569607057552791096247983043108084493152442142351653</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019456, TC-019456 (step 2)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>597673183262973146244415652604353992017250192758692</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019448, TC-019448 (step 2), TC-019448 (step 3)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>610413706106789797202356443782151316534383726311408</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019328, TC-019328 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>615521961372510375834602114004112633066407753460317</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019342</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>623949310803985444221301707241212441868509168063356</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019442, TC-019445, TC-019459</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>636068156793037766521461046521972821373074592555374</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019331, TC-019331 (step 2), TC-019331 (step 3)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>645973074800060325612528243206445316109538227140261</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019451, TC-019451 (step 2)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>657296218131355693584892021940896857521920344741043</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019454, TC-019454 (step 2), TC-019454 (step 3)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>660571273170459729753517904138451382146081384594899</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019446, TC-019446 (step 2)</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>666937098828514800982211145249446678887151506856158</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019517</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>677767728219649154493745009782447800564717956918362</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019330, TC-019330 (step 2), TC-019330 (step 3)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>694610429514546588354144062996006037436915970220402</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019500</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>699726747654456587707962621355044611228317003586101</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019481, TC-019481 (step 2)</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>708318062585139188040479492132081151491917242291973</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019444</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>710476982597613526217990282011461765553782502880021</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019433, TC-019433 (step 2)</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>721465593148372136759949352900191301238655594615263</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019368, TC-019368 (step 2)</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>736041172282001866218452414283214177496696929212752</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019329</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>742796933824523539972630905700220263947132834528479</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019430, TC-019430 (step 2), TC-019430 (step 3)</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>748780315748450926134046133116936610898449429041643</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019434, TC-019434 (step 2)</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>770032871641287796300654902779207399691282432667087</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019371</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>790901934807260929224743906580278310481349838981999</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019504, TC-019508</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>801089760366721038022121623041899656021865757425154</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019376, TC-019376 (step 2)</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>801759941632655568040287573341862008407731646247746</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019447, TC-019447 (step 2)</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>815977528767339618387166836693329645965361567437122</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019458, TC-019458 (step 2)</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>831252200343937206883912157838570672201685433963921</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019335, TC-019335 (step 2)</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>833359423393757222907962803059909377882708139262838</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019375, TC-019375 (step 2), TC-019375 (step 3), TC-019375 (step 4)</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>846143484684703218572754981434386565867450147711384</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019373, TC-019373 (step 2), TC-019373 (step 3)</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>863707331049746030914057248684544007486646709328747</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019437, TC-019437 (step 2)</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>876204482050597762214189752808364884836016372389117</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019326, TC-019326 (step 2)</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>891031705642491968522109271660878086079170454099777</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019367, TC-019367 (step 2)</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>892243736120151927683596082422943736934641038323746</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019479</td></tr><tr><td>85</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>892297947808678357752184886476728567490417587530593</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019435 (step 2)</td></tr><tr><td>86</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>908053225279220510390808558854711283329727608892741</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019489, TC-019489 (step 2)</td></tr><tr><td>87</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>921201916658830554889508842844093383176544431738117</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019343</td></tr><tr><td>88</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>921455006924962289721110762684380553763354816817104</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019325, TC-019325 (step 2)</td></tr><tr><td>89</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>923483151626304452248039356912707337701036830405401</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019428, TC-019428 (step 2)</td></tr><tr><td>90</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>962037128331069933240238961291857248990554968997077</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019482, TC-019482 (step 2)</td></tr><tr><td>91</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>974804510595255985933951921806842095304881136063789</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019432, TC-019432 (step 2)</td></tr></tbody></table>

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

**91 test cases · 94 test data files** (85 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 91 · `needs_client_input` 60 · `requires_review` 91<br>**Example:** **TC-019300**<br>**Test case IDs:** TC-019300..TC-019302, TC-019304..TC-019308, TC-019310..TC-019311, TC-019318..TC-019336, TC-019339, TC-019341..TC-019342, TC-019345..TC-019347, TC-019349..TC-019353, TC-019355..TC-019356, TC-019363..TC-019378, TC-019380..TC-019381, TC-019383..TC-019386, TC-019388..TC-019392, TC-019394..TC-019395, TC-019402..TC-019418, TC-019420..TC-019421, TC-019423<br>

<details><summary>All 91 test cases (ID - name)</summary>

• **TC-019300** (BR68_TS1_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019301 (BR68_TS1_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-019302 (BR68_TS1_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-019304 (BR68_TS1_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019305 (BR68_TS1_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-019306 (BR68_TS1_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-019307 (BR68_TS1_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019308 (BR68_TS1_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019310 (BR68_TS1_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019311 (BR68_TS1_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019318 (BR68_TS1_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019319 (BR68_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019320 (BR68_TS1_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019321 (BR68_TS1_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019322 (BR68_TS1_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019323 (BR68_TS1_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019324 (BR68_TS1_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-019325 (BR68_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019326 (BR68_TS1_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019327 (BR68_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019328 (BR68_TS1_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019329 (BR68_TS1_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019330 (BR68_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-019331 (BR68_TS1_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019332 (BR68_TS1_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019333 (BR68_TS1_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019334 (BR68_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019335 (BR68_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019336 (BR68_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019339 (BR68_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019341 (BR68_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019342 (BR68_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019345 (BR68_TS2_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019346 (BR68_TS2_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019347 (BR68_TS2_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019349 (BR68_TS2_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019350 (BR68_TS2_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-019351 (BR68_TS2_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-019352 (BR68_TS2_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019353 (BR68_TS2_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019355 (BR68_TS2_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019356 (BR68_TS2_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019363 (BR68_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019364 (BR68_TS2_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019365 (BR68_TS2_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019366 (BR68_TS2_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019367 (BR68_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019368 (BR68_TS2_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019369 (BR68_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019370 (BR68_TS2_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019371 (BR68_TS2_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019372 (BR68_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019373 (BR68_TS2_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019374 (BR68_TS2_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019375 (BR68_TS2_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019376 (BR68_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019377 (BR68_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019378 (BR68_TS2_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019380 (BR68_TS2_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019381 (BR68_TS2_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019383 (BR68_TS2_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019384 (BR68_TS3_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019385 (BR68_TS3_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019386 (BR68_TS3_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019388 (BR68_TS3_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019389 (BR68_TS3_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-019390 (BR68_TS3_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-019391 (BR68_TS3_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019392 (BR68_TS3_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019394 (BR68_TS3_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019395 (BR68_TS3_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019402 (BR68_TS3_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019403 (BR68_TS3_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019404 (BR68_TS3_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019405 (BR68_TS3_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019406 (BR68_TS3_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019407 (BR68_TS3_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019408 (BR68_TS3_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019409 (BR68_TS3_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019410 (BR68_TS3_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019411 (BR68_TS3_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019412 (BR68_TS3_TC21) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019413 (BR68_TS3_TC22) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019414 (BR68_TS3_TC23) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019415 (BR68_TS3_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019416 (BR68_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019417 (BR68_TS3_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019418 (BR68_TS3_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019420 (BR68_TS3_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019421 (BR68_TS3_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019423 (BR68_TS3_TC30) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019300** (BR68_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019300.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019300.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "223598572866292410562742",
      "CardDiscretionaryBlockData": "226226130598469045391470187817904761254852353710858",
      "EncryptedPINBlockData": "8AEBA1010AF6EBF5B222324043E562E1A0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193001",
      "ApprovalNumber": "L3MPWO",  // ❌ ACTUAL "L3MPWO" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `L3MPWO` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-019300.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019300.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 94 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0PBADP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019370</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3IX0CG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019327</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3K74FD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019416</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4926EB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019367</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>53YPEK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019335</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5U28VM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019368</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6GK66M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019334</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6VEXRI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019378</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>72JZA1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019411</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>89FACE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019369</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8GRHQP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019328</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8OCMSU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019332</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>95383R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019376</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>95SJOJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019373 (step 3)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9HWFCB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019412</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9OJNU3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019413</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9URGZX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019330</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AA9SPM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019414</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BCYD7X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019331 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EK5VM3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019415</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GSNOUI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019325</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GZX2OW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019371</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ILZP9V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019372</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JU5UIS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019409</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JYXPQ3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019408</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K4NCQ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019407</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L3MPWO</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-019300, TC-019301, TC-019302, TC-019304, TC-019305, TC-019306, TC-019307, TC-019308, TC-019310, TC-019311, TC-019318, TC-019319, TC-019320, TC-019321, TC-019322, TC-019323, TC-019324, TC-019339, TC-019341, TC-019342</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O14OB7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019377</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PIFE5I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019418</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PINXZQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019417</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PZLEGE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019336</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QH9Y6D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019329</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SGYXFY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019375</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TN3PM9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019410</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UGD8YJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019374</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UJZPSG</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-019345, TC-019346, TC-019347, TC-019349, TC-019350, TC-019351, TC-019352, TC-019353, TC-019355, TC-019356, TC-019363, TC-019364, TC-019365, TC-019366, TC-019380, TC-019381, TC-019383</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VH78QO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019331</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VUW99N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019333</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WT2SIX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019413 (step 3)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YGN132</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019373</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZNSGBS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019326</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZU0H6Z</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-019384, TC-019385, TC-019386, TC-019388, TC-019389, TC-019390, TC-019391, TC-019392, TC-019394, TC-019395, TC-019402, TC-019403, TC-019404, TC-019405, TC-019406, TC-019420, TC-019421, TC-019423</td></tr></tbody></table>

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

**27 test cases · 27 test data files** (27 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 17 · `requires_review` 27<br>**Example:** **TC-019334**<br>**Test case IDs:** TC-019334..TC-019336, TC-019376..TC-019378, TC-019416..TC-019418, TC-019437..TC-019439, TC-019455..TC-019457, TC-019473..TC-019475, TC-019482..TC-019483, TC-019489..TC-019490, TC-019496..TC-019497, TC-019502, TC-019507, TC-019512<br>

<details><summary>All 27 test cases (ID - name)</summary>

• **TC-019334** (BR68_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019335 (BR68_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019336 (BR68_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019376 (BR68_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019377 (BR68_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019378 (BR68_TS2_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019416 (BR68_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019417 (BR68_TS3_TC26) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019418 (BR68_TS3_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019437 (BR68_TS4_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-019438 (BR68_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019439 (BR68_TS4_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-019455 (BR68_TS5_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019456 (BR68_TS5_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019457 (BR68_TS5_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019473 (BR68_TS6_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019474 (BR68_TS6_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019475 (BR68_TS6_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019482 (BR68_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019483 (BR68_TS7_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019489 (BR68_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019490 (BR68_TS8_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019496 (BR68_TS9_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019497 (BR68_TS9_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019502 (BR68_TS10_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019507 (BR68_TS11_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019512 (BR68_TS12_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-019334** (BR68_TS1_TC27) · Positive · running_total<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019334.step1.purchase.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019334.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "593264424535931193830057",
      "CardDiscretionaryBlockData": "341230364095205688475289834216853560346853767711876",
      "EncryptedPINBlockData": "A0B4E0368CF50ECB112EE40BA27A0DAF869B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193341",
      "ApprovalNumber": "6GK66M",
      "LocalDateandLocalTime": "0615251430",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-019334.step2.reversal.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019334.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "593264424535931193830057",
      "CardDiscretionaryBlockData": "341230364095205688475289834216853560346853767711876",
      "EncryptedPINBlockData": "17E299E94058E683B8B9C1249A579D086A89",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193341",
      "ApprovalNumber": "0QTTWI",
      "LocalDateandLocalTime": "0615251430",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-019334.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019334.step3.totals.json>))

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
      "HardwareVersion": "2E395VDA",
      "SoftwareVersion": "6FRUIT5P",
      "FirmwareVersion": "R6VG7MTX",
      "SequenceNumber": "193342",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-019334.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019334.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 27 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>27</td><td>TC-019334 (step 3), TC-019335 (step 3), TC-019336 (step 2), TC-019376 (step 3), TC-019377 (step 3), TC-019378 (step 2), TC-019416 (step 3), TC-019417 (step 3), TC-019418 (step 2), TC-019437 (step 3), TC-019438 (step 3), TC-019439 (step 2), TC-019455 (step 3), TC-019456 (step 3), TC-019457 (step 2), TC-019473 (step 3), TC-019474 (step 3), TC-019475 (step 2), TC-019482 (step 3), TC-019483 (step 2), TC-019489 (step 3), TC-019490 (step 2), TC-019496 (step 3), TC-019497 (step 2), TC-019502 (step 2), TC-019507 (step 2), TC-019512 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 5: Variable Information Length is not the 3-digit length of its Variable Information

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-019341**<br>**Test case IDs:** TC-019341, TC-019383, TC-019423<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-019341** (BR68_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019383 (BR68_TS2_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019423 (BR68_TS3_TC30) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-019341** (BR68_TS1_TC31) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019341.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019341.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "223598572866292410562742",
      "CardDiscretionaryBlockData": "226226130598469045391470187817904761254852353710858",
      "EncryptedPINBlockData": "8AEBA1010AF6EBF5B222324043E562E1A0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193411",
      "ApprovalNumber": "L3MPWO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "7395"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-019341.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019341.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>3</td><td>TC-019341, TC-019383, TC-019423</td></tr></tbody></table>

</details>

---

## Defect 6: NFC Payment Tokenization Data Segment is sent without its Segment Type 123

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019405**<br>**Test case IDs:** TC-019405<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019405** (BR68_TS3_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-019405** (BR68_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019405.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019405.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "008663638317179662991514",
      "CardDiscretionaryBlockData": "133265914608650511800419549239304878552368534271691",
      "EncryptedPINBlockData": "DDF2A6A6336C094AFE918F4ED465FB83B62F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194051",
      "ApprovalNumber": "ZU0H6Z",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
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
      "TokenPANSuffix": "4938",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-019405.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019405.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-019405</td></tr></tbody></table>

</details>

---

## Defect 7: Transaction type not supported for debit card processing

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-019342**<br>**Test case IDs:** TC-019342..TC-019344<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-019342** (BR68_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019343 (BR68_TS1_TC33) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019344 (BR68_TS1_TC34) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-007` · High

</td>
<td align="left" valign="top">

**Test cases for debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Debit test cases use Mail/Phone Purchase (6), Mail/Phone Authorization Only (B) and Account Verification (A), which 10.2.2 (p.97) does not list for debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following point-of-sale transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following customer-activated transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-019342** (BR68_TS1_TC32) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for debit card processing  [D-PRG-007]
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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-019342.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019342.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "011"
      },
      "AccountNumber": "267139672259814135377629",
      "CardDiscretionaryBlockData": "615521961372510375834602114004112633066407753460317",
      "EncryptedPINBlockData": "CBAF4A249D5A7330F9BD2DC2CA466D257997",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193421",
      "ApprovalNumber": "L3MPWO",
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-019342</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-019344</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-019343</td></tr></tbody></table>

</details>

---

## Defect 8: Time-out reversal of a debit completion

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-019431**<br>**Test case IDs:** TC-019431, TC-019449, TC-019467<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-019431** (BR68_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019449 (BR68_TS5_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019467 (BR68_TS6_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-008` · High

</td>
<td align="left" valign="top">

**Debit test cases do not send a Time-out Reversal for a debit Completion.**<br><br>**Why this is a defect:** 2026-5 notes that a Time-out Reversal for a debit Completion transaction is not supported.<br><br>**Effect:** The flow tests a transaction the platform does not support; its outcome cannot be verified.<br><br>**Fix:** Remove the time-out reversal leg after the completion (or redesign as a negative test).<br><br>**Review:** ❌ confirmed - Debit flows send a Time-out Reversal of a Completion, which p.97 states is not supported.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-019431** (BR68_TS4_TC10) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 timeout_reversal (Transaction Type Z, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/2):**

```jsonc
{
  "step": 3,
  "category": "TIMEOUT_REVERSAL",
  "category_label": "Time-out Reversal",
  "role": "timeout_reversal",
  "message": "Time-out Reversal",
  "code": "Z",  // ❌ ACTUAL "Z" → ✅ EXPECTED: no Time-out Reversal of a debit Completion  [D-PRG-008]
  "prompt_code": null,
  "entry_code": "90",
  "of": 2,
  "links": "gen:PURCHASE>TIMEOUT_REVERSAL",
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
      "source_rule_id": "BR-40-9",
      "source_page": 40,
      "rule": "The Sequence Number of a TOR must be the same as the Sequence Number of the financial transaction being reversed.",
      "source_rule_ids": [
        "BR-40-9",
        "BR-45-4"
      ],
      "from_step": 2
    },
    {
      "type": "carry_request_field",
      "element_name": "Terminal Identifier",
      "source_rule_id": "BR-40-5",
      "source_page": 40,
      "rule": "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR.",
      "source_rule_ids": [
        "BR-40-5",
        "BR-45-1"
      ],
      "from_step": 2
    },
    {
      "type": "amount_relation",
      "element_name": "Nonfuel Amount",
      "source_rule_id": "BR-84-8",
      "source_page": 84,
      "rule": "Plan v7 W2: p.84 'The amount in a TOR request must be the amount requested in the original transaction'.",
      "relation": "equal",
      "source_rule_ids": [
        "BR-84-8"
      ],
      "from_step": 2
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
  "requires_prior_outcome": "no_response",
  "prior_outcome_basis": {
    "rule_id": "BR-43-3",
    "why": "a fault rule of its section that is not verified triggers it (SME)",
    "undecided": true
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-019431.step1.auth-only.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019431.step1.auth-only.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "968868960095709175627831",
      "CardDiscretionaryBlockData": "146510172916322613428774336917772563196080154118153",
      "EncryptedPINBlockData": "4A317E6D94ED4FFACB96FB744A2E728CDE07",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194311",
      "ApprovalNumber": "EDUOVO",
      "LocalDateandLocalTime": "0615251430",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-019431.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019431.step2.completion.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "968868960095709175627831",
      "CardDiscretionaryBlockData": "146510172916322613428774336917772563196080154118153",
      "EncryptedPINBlockData": "D9B61105DD97CCD43B488C0B13F2218EDF01",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194311",
      "ApprovalNumber": "53UEBL",
      "LocalDateandLocalTime": "0615251430",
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

<br>**Step 3 - timeout_reversal - Financial Transaction Request** ([TD-TC-019431.step3.timeout-reversal.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019431.step3.timeout-reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "Z",
        "CardType": "011"
      },
      "AccountNumber": "968868960095709175627831",
      "CardDiscretionaryBlockData": "146510172916322613428774336917772563196080154118153",
      "EncryptedPINBlockData": "DA4F491269FA03C000D379299673D5D96DCD",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194311",
      "ApprovalNumber": "N8JW51",
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** `/tx_legs/2/code`<br>• **Actual** = `Z` ❌<br>• **Expected** = no Time-out Reversal of a debit Completion ✅<br>• **Note**: step 3 time-out reverses the completion at step 2<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_cases/test_cases.jsonl>) → `/tx_legs/2/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/2/code</code></td><td><code>Z</code></td><td>no Time-out Reversal of a debit Completion</td><td>3</td><td>TC-019431, TC-019449, TC-019467</td></tr></tbody></table>

</details>

---

## Defect 9: Local Date and Local Time sent on a transaction that does not carry it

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

**99 test cases · 111 test data files** (87 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 99 · `needs_client_input` 72 · `requires_review` 99<br>**Example:** **TC-019424**<br>**Test case IDs:** TC-019325, TC-019327, TC-019334, TC-019342..TC-019344, TC-019367, TC-019369, TC-019376, TC-019407, TC-019409, TC-019416, TC-019424..TC-019440, TC-019442..TC-019483, TC-019485..TC-019502, TC-019504..TC-019513<br>

<details><summary>All 99 test cases (ID - name)</summary>

• TC-019325 (BR68_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019327 (BR68_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019334 (BR68_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019342 (BR68_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019343 (BR68_TS1_TC33) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019344 (BR68_TS1_TC34) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019367 (BR68_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019369 (BR68_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019376 (BR68_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019407 (BR68_TS3_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019409 (BR68_TS3_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019416 (BR68_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-019424** (BR68_TS4_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-019425 (BR68_TS4_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-019426 (BR68_TS4_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-019427 (BR68_TS4_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-019428 (BR68_TS4_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-019429 (BR68_TS4_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-019430 (BR68_TS4_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019431 (BR68_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019432 (BR68_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-019433 (BR68_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-019434 (BR68_TS4_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-019435 (BR68_TS4_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-019436 (BR68_TS4_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-019437 (BR68_TS4_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-019438 (BR68_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019439 (BR68_TS4_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-019440 (BR68_TS4_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-019442 (BR68_TS5_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-019443 (BR68_TS5_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019444 (BR68_TS5_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019445 (BR68_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-019446 (BR68_TS5_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-019447 (BR68_TS5_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-019448 (BR68_TS5_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019449 (BR68_TS5_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019450 (BR68_TS5_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-019451 (BR68_TS5_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-019452 (BR68_TS5_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-019453 (BR68_TS5_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019454 (BR68_TS5_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019455 (BR68_TS5_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019456 (BR68_TS5_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019457 (BR68_TS5_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019458 (BR68_TS5_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-019459 (BR68_TS5_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019460 (BR68_TS6_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-019461 (BR68_TS6_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019462 (BR68_TS6_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019463 (BR68_TS6_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-019464 (BR68_TS6_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-019465 (BR68_TS6_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-019466 (BR68_TS6_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019467 (BR68_TS6_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019468 (BR68_TS6_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-019469 (BR68_TS6_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-019470 (BR68_TS6_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-019471 (BR68_TS6_TC13) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019472 (BR68_TS6_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-019473 (BR68_TS6_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019474 (BR68_TS6_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019475 (BR68_TS6_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019476 (BR68_TS6_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-019477 (BR68_TS6_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019478 (BR68_TS7_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019479 (BR68_TS7_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-019480 (BR68_TS7_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-019481 (BR68_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019482 (BR68_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019483 (BR68_TS7_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019485 (BR68_TS8_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019486 (BR68_TS8_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019487 (BR68_TS8_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019488 (BR68_TS8_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019489 (BR68_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019490 (BR68_TS8_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019491 (BR68_TS8_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019492 (BR68_TS9_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019493 (BR68_TS9_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-019494 (BR68_TS9_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-019495 (BR68_TS9_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019496 (BR68_TS9_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019497 (BR68_TS9_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019498 (BR68_TS9_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019499 (BR68_TS10_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019500 (BR68_TS10_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-019501 (BR68_TS10_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-019502 (BR68_TS10_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019504 (BR68_TS11_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019505 (BR68_TS11_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-019506 (BR68_TS11_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-019507 (BR68_TS11_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019508 (BR68_TS11_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019509 (BR68_TS12_TC1) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019510 (BR68_TS12_TC2) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-019511 (BR68_TS12_TC3) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-019512 (BR68_TS12_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019513 (BR68_TS12_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-019424** (BR68_TS4_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-019424.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019424.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "017510963021445175350092",
      "CardDiscretionaryBlockData": "266960202140072376897299018314481462135582567741708",
      "EncryptedPINBlockData": "DCF1792F721991789AD61318C757F8BFB866",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194241",
      "ApprovalNumber": "K947ZD",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-019424.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019424.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 111 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>111</td><td>TC-019325 (step 2), TC-019327 (step 2), TC-019334 (step 2), TC-019342, TC-019343, TC-019344, TC-019367 (step 2), TC-019369 (step 2), TC-019376 (step 2), TC-019407 (step 2), TC-019409 (step 2), TC-019416 (step 2), TC-019424, TC-019425, TC-019426, TC-019427, TC-019428, TC-019429, TC-019430, TC-019430 (step 3), TC-019431, TC-019432, TC-019433, TC-019434, TC-019435, TC-019435 (step 2), TC-019436, TC-019437, TC-019438, TC-019439, TC-019440, TC-019442, TC-019443, TC-019444, TC-019445, TC-019446, TC-019447, TC-019448, TC-019448 (step 3), TC-019449, TC-019450, TC-019451, TC-019452, TC-019453, TC-019453 (step 2), TC-019454, TC-019455, TC-019456, TC-019457, TC-019458, TC-019459, TC-019460, TC-019461, TC-019462, TC-019463, TC-019464, TC-019465, TC-019466, TC-019466 (step 3), TC-019467, TC-019468, TC-019469, TC-019470, TC-019471, TC-019471 (step 2), TC-019472, TC-019473, TC-019474, TC-019475, TC-019476, TC-019477, TC-019478, TC-019479, TC-019480, TC-019481, TC-019481 (step 2), TC-019482, TC-019482 (step 2), TC-019483, TC-019485, TC-019486, TC-019487, TC-019488, TC-019488 (step 2), TC-019489, TC-019489 (step 2), TC-019490, TC-019491, TC-019492, TC-019493, TC-019494, TC-019495, TC-019495 (step 2), TC-019496, TC-019496 (step 2), TC-019497, TC-019498, TC-019499, TC-019500, TC-019501, TC-019502, TC-019504, TC-019505, TC-019506, TC-019507, TC-019508, TC-019509, TC-019510, TC-019511, TC-019512, TC-019513</td></tr></tbody></table>

</details>

---

## Defect 10: Debit void or completion sends full card discretionary (track) data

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

**30 test cases · 33 test data files** (27 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 30 · `needs_client_input` 16 · `requires_review` 30<br>**Example:** **TC-019429**<br>**Test case IDs:** TC-019325, TC-019327, TC-019334, TC-019367, TC-019369, TC-019376, TC-019407, TC-019409, TC-019416, TC-019429..TC-019433, TC-019438, TC-019440, TC-019447..TC-019451, TC-019456, TC-019458, TC-019465..TC-019469, TC-019474, TC-019476<br>

<details><summary>All 30 test cases (ID - name)</summary>

• TC-019325 (BR68_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019327 (BR68_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019334 (BR68_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019367 (BR68_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019369 (BR68_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019376 (BR68_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019407 (BR68_TS3_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019409 (BR68_TS3_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019416 (BR68_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-019429** (BR68_TS4_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-019430 (BR68_TS4_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019431 (BR68_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019432 (BR68_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-019433 (BR68_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-019438 (BR68_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019440 (BR68_TS4_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-019447 (BR68_TS5_TC6) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-019448 (BR68_TS5_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019449 (BR68_TS5_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019450 (BR68_TS5_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-019451 (BR68_TS5_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-019456 (BR68_TS5_TC15) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019458 (BR68_TS5_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-019465 (BR68_TS6_TC7) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-019466 (BR68_TS6_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019467 (BR68_TS6_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-019468 (BR68_TS6_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-019469 (BR68_TS6_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-019474 (BR68_TS6_TC16) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019476 (BR68_TS6_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-019` · Medium

</td>
<td align="left" valign="top">

**A debit void or completion carries only the Account Number and the 4-digit expiration date, not the full track data.**<br><br>**Why this is a defect:** 2026-5 Appendix J states that previously authorized credit and debit transactions (voids and completions) can only pass the account number and expiration date.<br><br>**Effect:** Full track data is stored and resent against debit authorizer regulatory requirements.<br><br>**Fix:** Send only the 4-digit expiration date (YYMM) in Card Discretionary Block Data on debit voids and completions.<br><br>**Review:** ❌ confirmed - Debit voids/reversals and completions send 51 characters of card discretionary data although Appendix J (p.638) allows only the account number and expiration date.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-019429** (BR68_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-019429.step1.auth-only.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019429.step1.auth-only.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "427552800346042019347489",
      "CardDiscretionaryBlockData": "258375818303651817655264605086483114192606465774018",
      "EncryptedPINBlockData": "76445D660B784A1364AB995D50D727D3C034",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194291",
      "ApprovalNumber": "2XWC8M",
      "LocalDateandLocalTime": "0615251430",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-019429.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019429.step2.completion.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "427552800346042019347489",
      "CardDiscretionaryBlockData": "258375818303651817655264605086483114192606465774018",  // ❌ ACTUAL "258375818303651817655264605086483114192606465774018" → ✅ EXPECTED: 2583  [D-LIF-019]
      "EncryptedPINBlockData": "3E60EF0EDAD66707C82336BDB129F4C52004",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194291",
      "ApprovalNumber": "3391NV",
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `258375818303651817655264605086483114192606465774018` ❌<br>• **Expected** = the 4-digit expiration date only (YYMM) ✅<br>• **Corrected value** = `2583`<br>• **Note**: completion at step 2: 51 characters of card discretionary data<br><br>**Check by hand:** [TD-TC-019429.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019429.step2.completion.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 33 occurrences of D-LIF-019 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>001133392639055487113642292411945421207172423573348</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019474 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>054623324804045038909842547037130689104835189037856</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019438 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>146510172916322613428774336917772563196080154118153</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019431 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>169565769192870464012276889938197943899855780044653</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019440 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>225349352728834131490981647993318137712652921886353</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019369 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>233144628828171009768681246352634394850766488683823</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019407 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>246644366391578699012444458160963042361518942022759</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019476 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>248691507592995375718739506182841240462059125279396</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019416 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>258375818303651817655264605086483114192606465774018</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019429 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341230364095205688475289834216853560346853767711876</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019334 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>441367076249569092945054232590817770570626338530633</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019327 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>468498900594802585862705787402061721052031150039283</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019467 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>485764672177057866663235855223030982451185921324249</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019449 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>490161087495717724015208825175375827883888699130268</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019465 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>493835422345396989524211477154307461321485999672628</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019450 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>515491833651181081779435805805239115354587515046541</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-019466 (step 2), TC-019466 (step 3)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>569607057552791096247983043108084493152442142351653</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019456 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>597673183262973146244415652604353992017250192758692</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-019448 (step 2), TC-019448 (step 3)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>645973074800060325612528243206445316109538227140261</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019451 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>650478250098542779612715164793057825327670602572630</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019409 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>710476982597613526217990282011461765553782502880021</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019433 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>742796933824523539972630905700220263947132834528479</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-019430 (step 2), TC-019430 (step 3)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>771407073346775079567939116635258481358422343000986</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019468 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>801089760366721038022121623041899656021865757425154</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019376 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>801759941632655568040287573341862008407731646247746</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019447 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>815977528767339618387166836693329645965361567437122</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019458 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>820737638326488736301232480105226253122333465000708</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019469 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>891031705642491968522109271660878086079170454099777</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019367 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>921455006924962289721110762684380553763354816817104</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019325 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>974804510595255985933951921806842095304881136063789</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-019432 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 11: Follow-up POS entry mode does not persist from the original transaction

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-019429**<br>**Test case IDs:** TC-019325, TC-019327, TC-019334, TC-019429..TC-019433, TC-019438, TC-019440<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-019325 (BR68_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019327 (BR68_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019334 (BR68_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-019429** (BR68_TS4_TC8) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-019430 (BR68_TS4_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019431 (BR68_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-019432 (BR68_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-019433 (BR68_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-019438 (BR68_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019440 (BR68_TS4_TC19) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-019429** (BR68_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-019429.step1.auth-only.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019429.step1.auth-only.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "427552800346042019347489",
      "CardDiscretionaryBlockData": "258375818303651817655264605086483114192606465774018",
      "EncryptedPINBlockData": "76445D660B784A1364AB995D50D727D3C034",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194291",
      "ApprovalNumber": "2XWC8M",
      "LocalDateandLocalTime": "0615251430",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-019429.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019429.step2.completion.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "427552800346042019347489",
      "CardDiscretionaryBlockData": "258375818303651817655264605086483114192606465774018",
      "EncryptedPINBlockData": "3E60EF0EDAD66707C82336BDB129F4C52004",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194291",
      "ApprovalNumber": "3391NV",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"  // ❌ ACTUAL "901" → ✅ EXPECTED: 021  [D-LIF-008]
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-019429.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019429.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-019325 (step 2), TC-019327 (step 2), TC-019334 (step 2), TC-019429 (step 2), TC-019430 (step 2), TC-019430 (step 3), TC-019431 (step 2), TC-019432 (step 2), TC-019433 (step 2), TC-019438 (step 2), TC-019440 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 12: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-019310**<br>**Test case IDs:** TC-019310, TC-019355, TC-019394<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-019310** (BR68_TS1_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019355 (BR68_TS2_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019394 (BR68_TS3_TC9) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-019310** (BR68_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019310.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019310.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "223598572866292410562742",
      "CardDiscretionaryBlockData": "226226130598469045391470187817904761254852353710858",
      "EncryptedPINBlockData": "8AEBA1010AF6EBF5B222324043E562E1A0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193101",
      "ApprovalNumber": "L3MPWO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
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
          "VariableInformation": "91235397"  // ❌ ACTUAL "91235397" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `91235397` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '91235397' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-019310.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019310.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>22965283</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019394</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>32866097</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019355</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>91235397</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019310</td></tr></tbody></table>

</details>

---

## Defect 13: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-019339**<br>**Test case IDs:** TC-019339, TC-019381, TC-019421<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-019339** (BR68_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019381 (BR68_TS2_TC28) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019421 (BR68_TS3_TC29) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-019339** (BR68_TS1_TC30) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019339.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019339.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "223598572866292410562742",
      "CardDiscretionaryBlockData": "226226130598469045391470187817904761254852353710858",
      "EncryptedPINBlockData": "8AEBA1010AF6EBF5B222324043E562E1A0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193391",
      "ApprovalNumber": "L3MPWO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-019339.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019339.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-019339, TC-019381, TC-019421</td></tr></tbody></table>

</details>

---

## Defect 14: Partial Approval Indicator in Table 009 contradicts Element 121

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-019305**<br>**Test case IDs:** TC-019305, TC-019350, TC-019389<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-019305** (BR68_TS1_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-019350 (BR68_TS2_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-019389 (BR68_TS3_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-019305** (BR68_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019305.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019305.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "223598572866292410562742",
      "CardDiscretionaryBlockData": "226226130598469045391470187817904761254852353710858",
      "EncryptedPINBlockData": "8AEBA1010AF6EBF5B222324043E562E1A0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "193051",
      "ApprovalNumber": "L3MPWO",
      "LocalDateandLocalTime": "0615251430",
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
          "VariableInformationIndicator": "009",
          "VariableInformationLength": "001",
          "VariableInformation": "0"  // ❌ ACTUAL "0" → ✅ EXPECTED: 1  [D-VI-057]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-019305.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019305.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>3</td><td>TC-019305, TC-019350, TC-019389</td></tr></tbody></table>

</details>

---

## Defect 15: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019405**<br>**Test case IDs:** TC-019405<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019405** (BR68_TS3_TC14) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-019405** (BR68_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019405.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019405.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "008663638317179662991514",
      "CardDiscretionaryBlockData": "133265914608650511800419549239304878552368534271691",
      "EncryptedPINBlockData": "DDF2A6A6336C094AFE918F4ED465FB83B62F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194051",
      "ApprovalNumber": "ZU0H6Z",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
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
      "TokenPANSuffix": "4938",  // ❌ ACTUAL "4938" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `4938` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-019405.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019405.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>4938</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-019405</td></tr></tbody></table>

</details>

---

## Defect 16: Step message label does not match the transaction actually sent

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

16

</td>
<td align="left" valign="top">

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 4 · `requires_review` 6<br>**Example:** **TC-019481**<br>**Test case IDs:** TC-019481..TC-019482, TC-019488..TC-019489, TC-019495..TC-019496<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-019481** (BR68_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019482 (BR68_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019488 (BR68_TS8_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019489 (BR68_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019495 (BR68_TS9_TC4) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019496 (BR68_TS9_TC5) - BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019481** (BR68_TS7_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Global Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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
  "requires_prior_outcome": "any",
  "prior_outcome_basis": null,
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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019481.step1.return.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019481.step1.return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "386202856197453267001109",
      "CardDiscretionaryBlockData": "699726747654456587707962621355044611228317003586101",
      "EncryptedPINBlockData": "1876E4619E01A1365E85D50246CC01A4B99A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194811",
      "ApprovalNumber": "WT2OYV",
      "LocalDateandLocalTime": "0615251430",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-019481.step2.void-return.json](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_data/TD-TC-019481.step2.void-return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "U",
        "CardType": "011"
      },
      "AccountNumber": "386202856197453267001109",
      "CardDiscretionaryBlockData": "699726747654456587707962621355044611228317003586101",
      "EncryptedPINBlockData": "42302FB02440E9DCAD21C30696E9504D8A40",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "194811",
      "ApprovalNumber": "7JW18E",
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_global_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>6</td><td>TC-019481 (step 2), TC-019482 (step 2), TC-019488 (step 2), TC-019489 (step 2), TC-019495 (step 2), TC-019496 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011320Z` · 2026-12-13 01:13 UTC
