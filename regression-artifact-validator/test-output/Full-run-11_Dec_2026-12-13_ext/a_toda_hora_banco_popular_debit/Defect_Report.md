# Full-run-11_Dec - a_toda_hora_banco_popular_debit (BR36 BUYPASS ATL105 A Toda Hora Banco Popular Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/a_toda_hora_banco_popular_debit](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit>) - BR `a_toda_hora_banco_popular_debit` (BR36 BUYPASS ATL105 A Toda Hora Banco Popular Debit, build `full-atl105-3a843de920`), validated only from this run's own files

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

**183 test cases · 279 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180<br>**Example:** **TC-012326**<br>**Test case IDs:** TC-012326..TC-012328, TC-012330..TC-012334, TC-012336..TC-012337, TC-012344..TC-012362, TC-012365, TC-012367..TC-012373, TC-012375..TC-012379, TC-012381..TC-012382, TC-012389..TC-012404, TC-012406..TC-012407, TC-012409..TC-012412, TC-012414..TC-012418, TC-012420..TC-012421, TC-012428..TC-012444, TC-012446..TC-012447, TC-012449..TC-012466, TC-012468..TC-012509, TC-012511..TC-012528, TC-012530..TC-012540, TC-012542..TC-012543<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-012326** (BR36_TS1_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-012327 (BR36_TS1_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-012328 (BR36_TS1_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-012330 (BR36_TS1_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-012331 (BR36_TS1_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-012332 (BR36_TS1_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-012333 (BR36_TS1_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-012334 (BR36_TS1_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-012336 (BR36_TS1_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012337 (BR36_TS1_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-012344 (BR36_TS1_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-012345 (BR36_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-012346 (BR36_TS1_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-012347 (BR36_TS1_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-012348 (BR36_TS1_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-012349 (BR36_TS1_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-012350 (BR36_TS1_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-012351 (BR36_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012352 (BR36_TS1_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-012353 (BR36_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012354 (BR36_TS1_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-012355 (BR36_TS1_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-012356 (BR36_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-012357 (BR36_TS1_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-012358 (BR36_TS1_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-012359 (BR36_TS1_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-012360 (BR36_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012361 (BR36_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012362 (BR36_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012365 (BR36_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012367 (BR36_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012368 (BR36_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012369 (BR36_TS1_TC33) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012370 (BR36_TS1_TC34) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-012371 (BR36_TS2_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012372 (BR36_TS2_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012373 (BR36_TS2_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012375 (BR36_TS2_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012376 (BR36_TS2_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-012377 (BR36_TS2_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-012378 (BR36_TS2_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012379 (BR36_TS2_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012381 (BR36_TS2_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012382 (BR36_TS2_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012389 (BR36_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012390 (BR36_TS2_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012391 (BR36_TS2_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012392 (BR36_TS2_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-012393 (BR36_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012394 (BR36_TS2_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012395 (BR36_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012396 (BR36_TS2_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012397 (BR36_TS2_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012398 (BR36_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012399 (BR36_TS2_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012400 (BR36_TS2_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012401 (BR36_TS2_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012402 (BR36_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012403 (BR36_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012404 (BR36_TS2_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012406 (BR36_TS2_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012407 (BR36_TS2_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012409 (BR36_TS2_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012410 (BR36_TS3_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012411 (BR36_TS3_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012412 (BR36_TS3_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012414 (BR36_TS3_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012415 (BR36_TS3_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-012416 (BR36_TS3_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-012417 (BR36_TS3_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012418 (BR36_TS3_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012420 (BR36_TS3_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012421 (BR36_TS3_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012428 (BR36_TS3_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012429 (BR36_TS3_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012430 (BR36_TS3_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012431 (BR36_TS3_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-012432 (BR36_TS3_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-012433 (BR36_TS3_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012434 (BR36_TS3_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012435 (BR36_TS3_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012436 (BR36_TS3_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012437 (BR36_TS3_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012438 (BR36_TS3_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012439 (BR36_TS3_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012440 (BR36_TS3_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012441 (BR36_TS3_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012442 (BR36_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012443 (BR36_TS3_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012444 (BR36_TS3_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012446 (BR36_TS3_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012447 (BR36_TS3_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012449 (BR36_TS3_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012450 (BR36_TS4_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-012451 (BR36_TS4_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-012452 (BR36_TS4_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-012453 (BR36_TS4_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-012454 (BR36_TS4_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-012455 (BR36_TS4_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-012456 (BR36_TS4_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012457 (BR36_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012458 (BR36_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-012459 (BR36_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-012460 (BR36_TS4_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-012461 (BR36_TS4_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-012462 (BR36_TS4_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-012463 (BR36_TS4_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-012464 (BR36_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012465 (BR36_TS4_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-012466 (BR36_TS4_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-012468 (BR36_TS5_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-012469 (BR36_TS5_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012470 (BR36_TS5_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012471 (BR36_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-012472 (BR36_TS5_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-012473 (BR36_TS5_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-012474 (BR36_TS5_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012475 (BR36_TS5_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012476 (BR36_TS5_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-012477 (BR36_TS5_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-012478 (BR36_TS5_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-012479 (BR36_TS5_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012480 (BR36_TS5_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012481 (BR36_TS5_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012482 (BR36_TS5_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012483 (BR36_TS5_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012484 (BR36_TS5_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-012485 (BR36_TS5_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012486 (BR36_TS6_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-012487 (BR36_TS6_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012488 (BR36_TS6_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012489 (BR36_TS6_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-012490 (BR36_TS6_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-012491 (BR36_TS6_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-012492 (BR36_TS6_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012493 (BR36_TS6_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012494 (BR36_TS6_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-012495 (BR36_TS6_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-012496 (BR36_TS6_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-012497 (BR36_TS6_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012498 (BR36_TS6_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012499 (BR36_TS6_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012500 (BR36_TS6_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012501 (BR36_TS6_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012502 (BR36_TS6_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-012503 (BR36_TS6_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012504 (BR36_TS7_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-012505 (BR36_TS7_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-012506 (BR36_TS7_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-012507 (BR36_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012508 (BR36_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012509 (BR36_TS7_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012511 (BR36_TS8_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012512 (BR36_TS8_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012513 (BR36_TS8_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012514 (BR36_TS8_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012515 (BR36_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012516 (BR36_TS8_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012517 (BR36_TS8_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012518 (BR36_TS9_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012519 (BR36_TS9_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012520 (BR36_TS9_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012521 (BR36_TS9_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012522 (BR36_TS9_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012523 (BR36_TS9_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012524 (BR36_TS9_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012525 (BR36_TS10_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-012526 (BR36_TS10_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-012527 (BR36_TS10_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-012528 (BR36_TS10_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012530 (BR36_TS11_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-012531 (BR36_TS11_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-012532 (BR36_TS11_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-012533 (BR36_TS11_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012534 (BR36_TS11_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012535 (BR36_TS12_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-012536 (BR36_TS12_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-012537 (BR36_TS12_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-012538 (BR36_TS12_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012539 (BR36_TS12_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012540 (BR36_TS6_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm)<br>• TC-012542 (BR36_TS4_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-012543 (BR36_TS4_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-012326** (BR36_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012326.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012326.json>))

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
      "AccountNumber": "640919326318861840338445",
      "CardDiscretionaryBlockData": "872945882734770454729325078466445415555645673089141",
      "EncryptedPINBlockData": "FB486405A53292E3AE7883BCECA5EE41CFB2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123261",
      "ApprovalNumber": "9QVHIL",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-012326.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012326.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 279 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>132</code></td><td>150</td><td>1</td><td>TC-012543</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-012540</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>146</code></td><td>164</td><td>1</td><td>TC-012542</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>6</td><td>TC-012355 (step 2), TC-012397 (step 2), TC-012437 (step 2), TC-012461 (step 2), TC-012479 (step 2), TC-012497 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>14</td><td>TC-012525, TC-012526, TC-012527, TC-012528, TC-012530, TC-012531, TC-012532, TC-012533, TC-012534, TC-012535, TC-012536, TC-012537, TC-012538, TC-012539</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>9</td><td>TC-012353 (step 2), TC-012354 (step 2), TC-012395 (step 2), TC-012396 (step 2), TC-012435 (step 2), TC-012436 (step 2), TC-012460 (step 2), TC-012478 (step 2), TC-012496 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>247</td><td>TC-012326, TC-012327, TC-012328, TC-012330, TC-012331, TC-012332, TC-012333, TC-012334, TC-012336, TC-012337, TC-012344, TC-012345, TC-012346, TC-012347, TC-012348, TC-012349, TC-012350, TC-012351, TC-012351 (step 2), TC-012352, TC-012352 (step 2), TC-012353, TC-012354, TC-012355, TC-012356, TC-012356 (step 2), TC-012356 (step 3), TC-012357, TC-012357 (step 2), TC-012357 (step 3), TC-012358, TC-012358 (step 2), TC-012359, TC-012359 (step 2), TC-012359 (step 3), TC-012359 (step 4), TC-012360, TC-012360 (step 2), TC-012361, TC-012361 (step 2), TC-012362, TC-012365, TC-012367, TC-012368, TC-012369, TC-012370, TC-012371, TC-012372, TC-012373, TC-012375, TC-012376, TC-012377, TC-012378, TC-012379, TC-012381, TC-012382, TC-012389, TC-012390, TC-012391, TC-012392, TC-012393, TC-012393 (step 2), TC-012394, TC-012394 (step 2), TC-012395, TC-012396, TC-012397, TC-012398, TC-012398 (step 2), TC-012398 (step 3), TC-012399, TC-012399 (step 2), TC-012399 (step 3), TC-012400, TC-012400 (step 2), TC-012401, TC-012401 (step 2), TC-012401 (step 3), TC-012401 (step 4), TC-012402, TC-012402 (step 2), TC-012403, TC-012403 (step 2), TC-012404, TC-012406, TC-012407, TC-012409, TC-012410, TC-012411, TC-012412, TC-012414, TC-012415, TC-012416, TC-012417, TC-012418, TC-012420, TC-012421, TC-012428, TC-012429, TC-012430, TC-012431, TC-012432, TC-012433, TC-012433 (step 2), TC-012434, TC-012434 (step 2), TC-012435, TC-012436, TC-012437, TC-012438, TC-012438 (step 2), TC-012438 (step 3), TC-012439, TC-012439 (step 2), TC-012439 (step 3), TC-012440, TC-012440 (step 2), TC-012441, TC-012441 (step 2), TC-012441 (step 3), TC-012441 (step 4), TC-012442, TC-012442 (step 2), TC-012443, TC-012443 (step 2), TC-012444, TC-012446, TC-012447, TC-012449, TC-012450, TC-012451, TC-012452, TC-012453, TC-012454, TC-012454 (step 2), TC-012455, TC-012455 (step 2), TC-012456, TC-012456 (step 2), TC-012456 (step 3), TC-012457, TC-012457 (step 2), TC-012457 (step 3), TC-012458, TC-012458 (step 2), TC-012459, TC-012459 (step 2), TC-012460, TC-012461, TC-012462, TC-012462 (step 2), TC-012462 (step 3), TC-012463, TC-012463 (step 2), TC-012464, TC-012464 (step 2), TC-012465, TC-012466, TC-012466 (step 2), TC-012468, TC-012469, TC-012470, TC-012471, TC-012472, TC-012472 (step 2), TC-012473, TC-012473 (step 2), TC-012474, TC-012474 (step 2), TC-012474 (step 3), TC-012475, TC-012475 (step 2), TC-012475 (step 3), TC-012476, TC-012476 (step 2), TC-012477, TC-012477 (step 2), TC-012478, TC-012479, TC-012480, TC-012480 (step 2), TC-012480 (step 3), TC-012481, TC-012481 (step 2), TC-012482, TC-012482 (step 2), TC-012483, TC-012484, TC-012484 (step 2), TC-012485, TC-012486, TC-012487, TC-012488, TC-012489, TC-012490, TC-012490 (step 2), TC-012491, TC-012491 (step 2), TC-012492, TC-012492 (step 2), TC-012492 (step 3), TC-012493, TC-012493 (step 2), TC-012493 (step 3), TC-012494, TC-012494 (step 2), TC-012495, TC-012495 (step 2), TC-012496, TC-012497, TC-012498, TC-012498 (step 2), TC-012498 (step 3), TC-012499, TC-012499 (step 2), TC-012500, TC-012500 (step 2), TC-012501, TC-012502, TC-012502 (step 2), TC-012503, TC-012504, TC-012505, TC-012506, TC-012507, TC-012507 (step 2), TC-012508, TC-012508 (step 2), TC-012509, TC-012511, TC-012512, TC-012513, TC-012514, TC-012514 (step 2), TC-012515, TC-012515 (step 2), TC-012516, TC-012517, TC-012518, TC-012519, TC-012520, TC-012521, TC-012521 (step 2), TC-012522, TC-012522 (step 2), TC-012523, TC-012524</td></tr></tbody></table>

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

**122 test cases · 186 test data files** (109 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 122 · `needs_client_input` 67 · `requires_review` 120<br>**Example:** **TC-012326**<br>**Test case IDs:** TC-012326..TC-012328, TC-012330..TC-012334, TC-012336..TC-012337, TC-012344..TC-012362, TC-012365, TC-012367..TC-012373, TC-012375..TC-012379, TC-012381..TC-012382, TC-012389..TC-012404, TC-012406..TC-012407, TC-012409, TC-012450..TC-012466, TC-012468..TC-012485, TC-012504..TC-012509, TC-012511..TC-012517, TC-012525..TC-012528, TC-012530..TC-012534, TC-012542..TC-012543<br>

<details><summary>All 122 test cases (ID - name)</summary>

• **TC-012326** (BR36_TS1_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-012327 (BR36_TS1_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-012328 (BR36_TS1_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-012330 (BR36_TS1_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-012331 (BR36_TS1_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-012332 (BR36_TS1_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-012333 (BR36_TS1_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-012334 (BR36_TS1_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-012336 (BR36_TS1_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012337 (BR36_TS1_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-012344 (BR36_TS1_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-012345 (BR36_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-012346 (BR36_TS1_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-012347 (BR36_TS1_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-012348 (BR36_TS1_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-012349 (BR36_TS1_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-012350 (BR36_TS1_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-012351 (BR36_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012352 (BR36_TS1_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-012353 (BR36_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012354 (BR36_TS1_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-012355 (BR36_TS1_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-012356 (BR36_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-012357 (BR36_TS1_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-012358 (BR36_TS1_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-012359 (BR36_TS1_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-012360 (BR36_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012361 (BR36_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012362 (BR36_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012365 (BR36_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012367 (BR36_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012368 (BR36_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012369 (BR36_TS1_TC33) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012370 (BR36_TS1_TC34) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-012371 (BR36_TS2_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012372 (BR36_TS2_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012373 (BR36_TS2_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012375 (BR36_TS2_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012376 (BR36_TS2_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-012377 (BR36_TS2_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-012378 (BR36_TS2_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012379 (BR36_TS2_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012381 (BR36_TS2_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012382 (BR36_TS2_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012389 (BR36_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012390 (BR36_TS2_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012391 (BR36_TS2_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012392 (BR36_TS2_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-012393 (BR36_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012394 (BR36_TS2_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012395 (BR36_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012396 (BR36_TS2_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012397 (BR36_TS2_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012398 (BR36_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012399 (BR36_TS2_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012400 (BR36_TS2_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012401 (BR36_TS2_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012402 (BR36_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012403 (BR36_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012404 (BR36_TS2_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012406 (BR36_TS2_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012407 (BR36_TS2_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012409 (BR36_TS2_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012450 (BR36_TS4_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-012451 (BR36_TS4_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-012452 (BR36_TS4_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-012453 (BR36_TS4_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-012454 (BR36_TS4_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-012455 (BR36_TS4_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-012456 (BR36_TS4_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012457 (BR36_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012458 (BR36_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-012459 (BR36_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-012460 (BR36_TS4_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-012461 (BR36_TS4_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-012462 (BR36_TS4_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-012463 (BR36_TS4_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-012464 (BR36_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012465 (BR36_TS4_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-012466 (BR36_TS4_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-012468 (BR36_TS5_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-012469 (BR36_TS5_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012470 (BR36_TS5_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012471 (BR36_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-012472 (BR36_TS5_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-012473 (BR36_TS5_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-012474 (BR36_TS5_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012475 (BR36_TS5_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012476 (BR36_TS5_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-012477 (BR36_TS5_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-012478 (BR36_TS5_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-012479 (BR36_TS5_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012480 (BR36_TS5_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012481 (BR36_TS5_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012482 (BR36_TS5_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012483 (BR36_TS5_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012484 (BR36_TS5_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-012485 (BR36_TS5_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012504 (BR36_TS7_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-012505 (BR36_TS7_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-012506 (BR36_TS7_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-012507 (BR36_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012508 (BR36_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012509 (BR36_TS7_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012511 (BR36_TS8_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012512 (BR36_TS8_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012513 (BR36_TS8_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012514 (BR36_TS8_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012515 (BR36_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012516 (BR36_TS8_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012517 (BR36_TS8_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012525 (BR36_TS10_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-012526 (BR36_TS10_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-012527 (BR36_TS10_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-012528 (BR36_TS10_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012530 (BR36_TS11_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-012531 (BR36_TS11_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-012532 (BR36_TS11_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-012533 (BR36_TS11_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012534 (BR36_TS11_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012542 (BR36_TS4_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-012543 (BR36_TS4_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-012326** (BR36_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012326.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012326.json>))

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
      "AccountNumber": "640919326318861840338445",
      "CardDiscretionaryBlockData": "872945882734770454729325078466445415555645673089141",  // ❌ ACTUAL "872945882734770454729325078466445415555645673089141" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "FB486405A53292E3AE7883BCECA5EE41CFB2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123261",
      "ApprovalNumber": "9QVHIL",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `872945882734770454729325078466445415555645673089141` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-012326.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012326.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 186 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>018687027285070337369877207538121300926864476550972</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012480, TC-012480 (step 2), TC-012480 (step 3)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>051208231745804385746540767888022126645747177542020</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012464, TC-012464 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>054055179387861831111888795695869756859978152457859</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012514, TC-012514 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>059501760243418630328522496358163902337952143915061</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012543</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>060322790194487944690201958232082934443360913792617</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012515, TC-012515 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>069426297691323437532100771933940076079319824423577</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-012401, TC-012401 (step 2), TC-012401 (step 3), TC-012401 (step 4)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>090036844159622694535561817816686775818747427873143</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012454, TC-012454 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>093940146619778000786082678277977042861620360218781</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012531</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>095810864983990801400459875095888211746749161990092</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012476, TC-012476 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>103991038316318606828518624908786654908129529909952</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012461</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>136943407942138701942201741368947796058877290602116</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012327</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>146531262415559964494224551870969039422141740829617</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012372</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>150845640153821516867285108136386071311363666146172</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012395, TC-012395 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>150847460557051323761396984616951736187088595789253</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012511, TC-012517</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>158600577029083167179018366674711391232683463704671</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012484, TC-012484 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>200531141733580206831770642157052589574491816072777</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012475, TC-012475 (step 2), TC-012475 (step 3)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>203303220460938169671111596015277259817232429851252</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012461 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>204615923668825669491999632392385107296177684125245</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012373</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>236370042775141420321991109412047995936450985744647</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012402, TC-012402 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>243291668924555457114838835719700452795850003145825</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012357, TC-012357 (step 2), TC-012357 (step 3)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>252781807121729443234794986139589291274806372967973</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012358, TC-012358 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>262442806651919569418369885612958539293211898761281</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012507, TC-012507 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>262698703933618879197780925766424470757748782103213</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012397</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>290720656640330068344355130428069532161382403644261</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012465</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>291987260479981466259464458903189177337304126381017</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012455, TC-012455 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>296788749381723596528065729640581624761244515221305</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012478, TC-012478 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>315828148531747877710080236201675132502963651958853</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012477, TC-012477 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>318132802324290915182580920416784106311775211667767</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012542</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>326400739859134233807842543488371832168335237337122</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012404</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>348526701917137902165379193356068149090158332262245</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012459, TC-012459 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>401315131608199751557121361820753326933576097352862</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-012359, TC-012359 (step 2), TC-012359 (step 3), TC-012359 (step 4)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>418245478272486645919657179933995889571214521812565</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012452</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>427552626264105397783439194462526074976837165950433</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012472, TC-012472 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>437469775424253055489788354984547983264050702580260</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012469</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>446555981892069340852564748382907130646492377909956</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012526</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>461990896199355885328399566398244247032631150626592</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012527</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>481050527765952454201932206503815049428345579112478</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012362</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>519270594032636482387558183276808619101068742873017</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012508, TC-012508 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>524287308778340812134646024816885719161170797605844</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012361, TC-012361 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>532363638369306745274228640414201954173814044918954</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012506</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>551797746231809317123329192967041076894719053090803</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012396, TC-012396 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>559938520082305044294045969002686936969173709658024</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012512</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>560178896185458351211461036114237098345955502571666</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012355</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>571542308640224637888592039208542989062530373340000</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012328</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>621544327214742989814320512834910122167732718781355</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012353, TC-012353 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>637388406900481872429821628460290477183097120669979</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012504</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>640119425170896201143281924736660941964940143565116</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012451</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>645881250210204632568999569493382163534378954995634</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012505</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>653918447828227604111476470032632522419054923835537</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012368</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>659754870850349979212752634329466391588680672163448</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012466, TC-012466 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>664193646398052566191424512519760670645724735749534</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012450, TC-012453</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>669417067628994022350361550279943288506104616257049</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-012371, TC-012375, TC-012376, TC-012377, TC-012378, TC-012379, TC-012381, TC-012382, TC-012389, TC-012390, TC-012391, TC-012392, TC-012406, TC-012407, TC-012409</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>677962158397263402597923200426809762567878803429246</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012513</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>689204689318899037311965363047527545538443093523751</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012369</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>730940489043041956958280019015780436882110235731163</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012468, TC-012471, TC-012485</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>739699658161155565752445031994196841496185724640851</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012509</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>740522354534283570362831020531308805736277578952880</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012482, TC-012482 (step 2)</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>762218396722379716394814187907773735045014374369006</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012528</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>769234665342500291861053949696201780437187299138533</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012456, TC-012456 (step 2), TC-012456 (step 3)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>775535486449477449982942826238106624523567055916906</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012400, TC-012400 (step 2)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>778697450090070836410118387186568842070202775374409</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012355 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>786746704605447696256959407471956856416987167682347</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012479</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>803017520491317542025090785370197865327670982143296</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012356, TC-012356 (step 2), TC-012356 (step 3)</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>811633082407597571766672814864126769764909838961157</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012470</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>814484591167863823733636264361126423631847264589162</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012473, TC-012473 (step 2)</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>818528662618130810912974366399932601277025018273692</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012462, TC-012462 (step 2), TC-012462 (step 3)</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>826174793548415848444351914521375216514261173102424</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012530, TC-012534</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>826895082778708762833925530564719234231215885883575</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012403, TC-012403 (step 2)</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>829318251338101720871808035710713848060021783609688</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012463, TC-012463 (step 2)</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>838237995184632473864757713532198646727958988658778</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012483</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>841749974152354185788483880744677301590372323019985</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012397 (step 2)</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>872945882734770454729325078466445415555645673089141</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>17</td><td>TC-012326, TC-012330, TC-012331, TC-012332, TC-012333, TC-012334, TC-012336, TC-012337, TC-012344, TC-012345, TC-012346, TC-012347, TC-012348, TC-012349, TC-012350, TC-012365, TC-012367</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>893269530968240234357843434999856676761570926161763</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012525</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>899029537466797740414443936346309923142651003943327</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012360, TC-012360 (step 2)</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>918945355812084342420253639877185451845052447217622</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012393, TC-012393 (step 2)</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>923481555617516126059126201717220951615302275310395</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012352, TC-012352 (step 2)</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>931173461460710377362998703179274471181978427910977</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012398, TC-012398 (step 2), TC-012398 (step 3)</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>933439445282531216946749604761356292373339588861551</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012481, TC-012481 (step 2)</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>933665831383501137820954413733581735375232092485426</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012458, TC-012458 (step 2)</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>936710755426535990826543174048310459023158533565095</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012457, TC-012457 (step 2), TC-012457 (step 3)</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>939504626117608797097883902522913597053680698295648</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012399, TC-012399 (step 2), TC-012399 (step 3)</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>950634745940537899495589137001436781634529420894989</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012516</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>954332230464811276501230505562458849068254402387968</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012354, TC-012354 (step 2)</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>964325016480916811698574053795732739194424871152686</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012479 (step 2)</td></tr><tr><td>85</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>966838037495242495078235423266501736741640898355471</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012474, TC-012474 (step 2), TC-012474 (step 3)</td></tr><tr><td>86</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>970676067994210113017823936311186654090637253177792</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012460, TC-012460 (step 2)</td></tr><tr><td>87</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>976437121734014580891266193567450142361284960445191</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012532</td></tr><tr><td>88</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>980777750778898473893280322327440865408628576958946</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012533</td></tr><tr><td>89</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>987243559364417577674872934979215404461934966729266</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012351, TC-012351 (step 2)</td></tr><tr><td>90</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>989725751908472354121837189082669123895738394606048</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012370</td></tr><tr><td>91</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>998775330539827524087227316505232244950010133170876</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012394, TC-012394 (step 2)</td></tr></tbody></table>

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

**91 test cases · 94 test data files** (85 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 91 · `needs_client_input` 60 · `requires_review` 91<br>**Example:** **TC-012326**<br>**Test case IDs:** TC-012326..TC-012328, TC-012330..TC-012334, TC-012336..TC-012337, TC-012344..TC-012362, TC-012365, TC-012367..TC-012368, TC-012371..TC-012373, TC-012375..TC-012379, TC-012381..TC-012382, TC-012389..TC-012404, TC-012406..TC-012407, TC-012409..TC-012412, TC-012414..TC-012418, TC-012420..TC-012421, TC-012428..TC-012444, TC-012446..TC-012447, TC-012449<br>

<details><summary>All 91 test cases (ID - name)</summary>

• **TC-012326** (BR36_TS1_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-012327 (BR36_TS1_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-012328 (BR36_TS1_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-012330 (BR36_TS1_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-012331 (BR36_TS1_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-012332 (BR36_TS1_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-012333 (BR36_TS1_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-012334 (BR36_TS1_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-012336 (BR36_TS1_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012337 (BR36_TS1_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-012344 (BR36_TS1_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-012345 (BR36_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-012346 (BR36_TS1_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-012347 (BR36_TS1_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-012348 (BR36_TS1_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-012349 (BR36_TS1_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-012350 (BR36_TS1_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-012351 (BR36_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012352 (BR36_TS1_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-012353 (BR36_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012354 (BR36_TS1_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-012355 (BR36_TS1_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-012356 (BR36_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-012357 (BR36_TS1_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-012358 (BR36_TS1_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-012359 (BR36_TS1_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-012360 (BR36_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012361 (BR36_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012362 (BR36_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012365 (BR36_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012367 (BR36_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012368 (BR36_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012371 (BR36_TS2_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012372 (BR36_TS2_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012373 (BR36_TS2_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012375 (BR36_TS2_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012376 (BR36_TS2_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-012377 (BR36_TS2_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-012378 (BR36_TS2_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012379 (BR36_TS2_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012381 (BR36_TS2_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012382 (BR36_TS2_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012389 (BR36_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012390 (BR36_TS2_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012391 (BR36_TS2_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012392 (BR36_TS2_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-012393 (BR36_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012394 (BR36_TS2_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012395 (BR36_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012396 (BR36_TS2_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012397 (BR36_TS2_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012398 (BR36_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012399 (BR36_TS2_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012400 (BR36_TS2_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012401 (BR36_TS2_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012402 (BR36_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012403 (BR36_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012404 (BR36_TS2_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012406 (BR36_TS2_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012407 (BR36_TS2_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012409 (BR36_TS2_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012410 (BR36_TS3_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012411 (BR36_TS3_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012412 (BR36_TS3_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012414 (BR36_TS3_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012415 (BR36_TS3_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-012416 (BR36_TS3_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-012417 (BR36_TS3_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012418 (BR36_TS3_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012420 (BR36_TS3_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012421 (BR36_TS3_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012428 (BR36_TS3_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012429 (BR36_TS3_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012430 (BR36_TS3_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012431 (BR36_TS3_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-012432 (BR36_TS3_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-012433 (BR36_TS3_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012434 (BR36_TS3_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012435 (BR36_TS3_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012436 (BR36_TS3_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012437 (BR36_TS3_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012438 (BR36_TS3_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012439 (BR36_TS3_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012440 (BR36_TS3_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012441 (BR36_TS3_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012442 (BR36_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012443 (BR36_TS3_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012444 (BR36_TS3_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012446 (BR36_TS3_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012447 (BR36_TS3_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012449 (BR36_TS3_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-012326** (BR36_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012326.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012326.json>))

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
      "AccountNumber": "640919326318861840338445",
      "CardDiscretionaryBlockData": "872945882734770454729325078466445415555645673089141",
      "EncryptedPINBlockData": "FB486405A53292E3AE7883BCECA5EE41CFB2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123261",
      "ApprovalNumber": "9QVHIL",  // ❌ ACTUAL "9QVHIL" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `9QVHIL` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-012326.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012326.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 94 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>04OCW1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012441</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0LFFE4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012361</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0N4KCP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012439</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2DK2D6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012440</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2J51CB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012402</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>38JMM1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012394</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4TJ4HW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012362</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6K1IEO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012397</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6RI5SB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012351</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6WZO8A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012359</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7NKCGR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012443</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8T7Q61</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012396</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9PMN33</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012403</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9QVHIL</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-012326, TC-012327, TC-012328, TC-012330, TC-012331, TC-012332, TC-012333, TC-012334, TC-012336, TC-012337, TC-012344, TC-012345, TC-012346, TC-012347, TC-012348, TC-012349, TC-012350, TC-012365, TC-012367, TC-012368</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9RX205</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012433</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9U0NB1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012437</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9VOA9H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012442</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BH3MSB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012439 (step 3)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CXATHJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012399 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DGREGW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012444</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G7QY7N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012360</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GIAPM4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012393</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GK8O36</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012438</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H0HL1H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012358</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H1H2BS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012352</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HFK0Z2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012353</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IJP7L2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012436</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JMFRXN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012404</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NOSO80</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012434</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NT2HBW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012400</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NY99D9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012355</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R6GSC1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012357</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U2GAJ2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012356</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VM1SYG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012354</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VN0XNZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012395</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WFCPI6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012401</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y81QA9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012435</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y8DSQ1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012399</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YHNOZY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012398</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YSTP2L</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-012371, TC-012372, TC-012373, TC-012375, TC-012376, TC-012377, TC-012378, TC-012379, TC-012381, TC-012382, TC-012389, TC-012390, TC-012391, TC-012392, TC-012406, TC-012407, TC-012409</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZH2BJB</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-012410, TC-012411, TC-012412, TC-012414, TC-012415, TC-012416, TC-012417, TC-012418, TC-012420, TC-012421, TC-012428, TC-012429, TC-012430, TC-012431, TC-012432, TC-012446, TC-012447, TC-012449</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZRQPDL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012357 (step 3)</td></tr></tbody></table>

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

**27 test cases · 27 test data files** (27 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 17 · `requires_review` 27<br>**Example:** **TC-012360**<br>**Test case IDs:** TC-012360..TC-012362, TC-012402..TC-012404, TC-012442..TC-012444, TC-012463..TC-012465, TC-012481..TC-012483, TC-012499..TC-012501, TC-012508..TC-012509, TC-012515..TC-012516, TC-012522..TC-012523, TC-012528, TC-012533, TC-012538<br>

<details><summary>All 27 test cases (ID - name)</summary>

• **TC-012360** (BR36_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012361 (BR36_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012362 (BR36_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012402 (BR36_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012403 (BR36_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012404 (BR36_TS2_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012442 (BR36_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012443 (BR36_TS3_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012444 (BR36_TS3_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012463 (BR36_TS4_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-012464 (BR36_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012465 (BR36_TS4_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-012481 (BR36_TS5_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012482 (BR36_TS5_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012483 (BR36_TS5_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012499 (BR36_TS6_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012500 (BR36_TS6_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012501 (BR36_TS6_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012508 (BR36_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012509 (BR36_TS7_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012515 (BR36_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012516 (BR36_TS8_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012522 (BR36_TS9_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012523 (BR36_TS9_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012528 (BR36_TS10_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012533 (BR36_TS11_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012538 (BR36_TS12_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-012360** (BR36_TS1_TC27) · Positive · running_total<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012360.step1.purchase.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012360.step1.purchase.json>))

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
      "AccountNumber": "997769886548025977457986",
      "CardDiscretionaryBlockData": "899029537466797740414443936346309923142651003943327",
      "EncryptedPINBlockData": "B007147F27B5CA205DF27CE8DC963A8CD0F3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123601",
      "ApprovalNumber": "G7QY7N",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-012360.step2.reversal.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012360.step2.reversal.json>))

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
      "AccountNumber": "997769886548025977457986",
      "CardDiscretionaryBlockData": "899029537466797740414443936346309923142651003943327",
      "EncryptedPINBlockData": "2FFB38F08FD443BE9391F6FF144EAAC4D5D2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123601",
      "ApprovalNumber": "1NOZ3K",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-012360.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012360.step3.totals.json>))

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
      "HardwareVersion": "J7XCNXPL",
      "SoftwareVersion": "4XU42V0F",
      "FirmwareVersion": "LULG8DAF",
      "SequenceNumber": "123602",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-012360.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012360.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 27 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>27</td><td>TC-012360 (step 3), TC-012361 (step 3), TC-012362 (step 2), TC-012402 (step 3), TC-012403 (step 3), TC-012404 (step 2), TC-012442 (step 3), TC-012443 (step 3), TC-012444 (step 2), TC-012463 (step 3), TC-012464 (step 3), TC-012465 (step 2), TC-012481 (step 3), TC-012482 (step 3), TC-012483 (step 2), TC-012499 (step 3), TC-012500 (step 3), TC-012501 (step 2), TC-012508 (step 3), TC-012509 (step 2), TC-012515 (step 3), TC-012516 (step 2), TC-012522 (step 3), TC-012523 (step 2), TC-012528 (step 2), TC-012533 (step 2), TC-012538 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-012367**<br>**Test case IDs:** TC-012367, TC-012409, TC-012449<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-012367** (BR36_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012409 (BR36_TS2_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012449 (BR36_TS3_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-012367** (BR36_TS1_TC31) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012367.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012367.json>))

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
      "AccountNumber": "640919326318861840338445",
      "CardDiscretionaryBlockData": "872945882734770454729325078466445415555645673089141",
      "EncryptedPINBlockData": "FB486405A53292E3AE7883BCECA5EE41CFB2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123671",
      "ApprovalNumber": "9QVHIL",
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
          "VariableInformation": "2077"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-012367.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012367.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>3</td><td>TC-012367, TC-012409, TC-012449</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-012431**<br>**Test case IDs:** TC-012431<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-012431** (BR36_TS3_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-012431** (BR36_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012431.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>))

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
      "AccountNumber": "482050257363853992020391",
      "CardDiscretionaryBlockData": "811948911762565525219611829166836858969309193785827",
      "EncryptedPINBlockData": "283C473FEC0F0ADFFD8906BF7B99409B8A6F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124311",
      "ApprovalNumber": "ZH2BJB",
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
      "TokenPANSuffix": "2458",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-012431.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-012431</td></tr></tbody></table>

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-012368**<br>**Test case IDs:** TC-012368..TC-012370<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-012368** (BR36_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012369 (BR36_TS1_TC33) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012370 (BR36_TS1_TC34) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-007` · High

</td>
<td align="left" valign="top">

**Test cases for debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Debit test cases use Mail/Phone Purchase (6), Mail/Phone Authorization Only (B) and Account Verification (A), which 10.2.2 (p.97) does not list for debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following point-of-sale transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following customer-activated transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-012368** (BR36_TS1_TC32) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-012368.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012368.json>))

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
      "AccountNumber": "714017174851350456048444",
      "CardDiscretionaryBlockData": "653918447828227604111476470032632522419054923835537",
      "EncryptedPINBlockData": "5334CBE56F2399F8B3169A16F075D22A7FCA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123681",
      "ApprovalNumber": "9QVHIL",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-012368</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-012370</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-012369</td></tr></tbody></table>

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-012457**<br>**Test case IDs:** TC-012457, TC-012475, TC-012493<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-012457** (BR36_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012475 (BR36_TS5_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012493 (BR36_TS6_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-008` · High

</td>
<td align="left" valign="top">

**Debit test cases do not send a Time-out Reversal for a debit Completion.**<br><br>**Why this is a defect:** 2026-5 notes that a Time-out Reversal for a debit Completion transaction is not supported.<br><br>**Effect:** The flow tests a transaction the platform does not support; its outcome cannot be verified.<br><br>**Fix:** Remove the time-out reversal leg after the completion (or redesign as a negative test).<br><br>**Review:** ❌ confirmed - Debit flows send a Time-out Reversal of a Completion, which p.97 states is not supported.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-012457** (BR36_TS4_TC10) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 timeout_reversal (Transaction Type Z, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/2):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-012457.step1.auth-only.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012457.step1.auth-only.json>))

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
      "AccountNumber": "267911780963514438273023",
      "CardDiscretionaryBlockData": "936710755426535990826543174048310459023158533565095",
      "EncryptedPINBlockData": "9722092DA3ACA63C0CF6AB2696C166EBB174",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124571",
      "ApprovalNumber": "K6HEQF",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-012457.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012457.step2.completion.json>))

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
      "AccountNumber": "267911780963514438273023",
      "CardDiscretionaryBlockData": "936710755426535990826543174048310459023158533565095",
      "EncryptedPINBlockData": "06DAC5CB976B2A1F1FD8300B9CF86F1232AF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124571",
      "ApprovalNumber": "ZQUXX4",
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

<br>**Step 3 - timeout_reversal - Financial Transaction Request** ([TD-TC-012457.step3.timeout-reversal.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012457.step3.timeout-reversal.json>))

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
      "AccountNumber": "267911780963514438273023",
      "CardDiscretionaryBlockData": "936710755426535990826543174048310459023158533565095",
      "EncryptedPINBlockData": "CD011353AA67CF8B3677E4940A0B685A04D3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124571",
      "ApprovalNumber": "RKFEDS",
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

**What is wrong:** `/tx_legs/2/code`<br>• **Actual** = `Z` ❌<br>• **Expected** = no Time-out Reversal of a debit Completion ✅<br>• **Note**: step 3 time-out reverses the completion at step 2<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl>) → `/tx_legs/2/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/2/code</code></td><td><code>Z</code></td><td>no Time-out Reversal of a debit Completion</td><td>3</td><td>TC-012457, TC-012475, TC-012493</td></tr></tbody></table>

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

**99 test cases · 111 test data files** (87 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 99 · `needs_client_input` 72 · `requires_review` 99<br>**Example:** **TC-012450**<br>**Test case IDs:** TC-012351, TC-012353, TC-012360, TC-012368..TC-012370, TC-012393, TC-012395, TC-012402, TC-012433, TC-012435, TC-012442, TC-012450..TC-012466, TC-012468..TC-012509, TC-012511..TC-012528, TC-012530..TC-012539<br>

<details><summary>All 99 test cases (ID - name)</summary>

• TC-012351 (BR36_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012353 (BR36_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012360 (BR36_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012368 (BR36_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012369 (BR36_TS1_TC33) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012370 (BR36_TS1_TC34) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-012393 (BR36_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012395 (BR36_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012402 (BR36_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012433 (BR36_TS3_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012435 (BR36_TS3_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012442 (BR36_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-012450** (BR36_TS4_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-012451 (BR36_TS4_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-012452 (BR36_TS4_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-012453 (BR36_TS4_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-012454 (BR36_TS4_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-012455 (BR36_TS4_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-012456 (BR36_TS4_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012457 (BR36_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012458 (BR36_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-012459 (BR36_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-012460 (BR36_TS4_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-012461 (BR36_TS4_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-012462 (BR36_TS4_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-012463 (BR36_TS4_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-012464 (BR36_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012465 (BR36_TS4_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-012466 (BR36_TS4_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-012468 (BR36_TS5_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-012469 (BR36_TS5_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012470 (BR36_TS5_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012471 (BR36_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-012472 (BR36_TS5_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-012473 (BR36_TS5_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-012474 (BR36_TS5_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012475 (BR36_TS5_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012476 (BR36_TS5_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-012477 (BR36_TS5_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-012478 (BR36_TS5_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-012479 (BR36_TS5_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012480 (BR36_TS5_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012481 (BR36_TS5_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012482 (BR36_TS5_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012483 (BR36_TS5_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012484 (BR36_TS5_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-012485 (BR36_TS5_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012486 (BR36_TS6_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-012487 (BR36_TS6_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012488 (BR36_TS6_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012489 (BR36_TS6_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-012490 (BR36_TS6_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-012491 (BR36_TS6_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-012492 (BR36_TS6_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012493 (BR36_TS6_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012494 (BR36_TS6_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-012495 (BR36_TS6_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-012496 (BR36_TS6_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-012497 (BR36_TS6_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012498 (BR36_TS6_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-012499 (BR36_TS6_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012500 (BR36_TS6_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012501 (BR36_TS6_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012502 (BR36_TS6_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-012503 (BR36_TS6_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012504 (BR36_TS7_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-012505 (BR36_TS7_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-012506 (BR36_TS7_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-012507 (BR36_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012508 (BR36_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012509 (BR36_TS7_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012511 (BR36_TS8_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012512 (BR36_TS8_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012513 (BR36_TS8_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012514 (BR36_TS8_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012515 (BR36_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012516 (BR36_TS8_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012517 (BR36_TS8_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012518 (BR36_TS9_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012519 (BR36_TS9_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-012520 (BR36_TS9_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-012521 (BR36_TS9_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012522 (BR36_TS9_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012523 (BR36_TS9_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012524 (BR36_TS9_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012525 (BR36_TS10_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-012526 (BR36_TS10_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-012527 (BR36_TS10_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-012528 (BR36_TS10_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012530 (BR36_TS11_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-012531 (BR36_TS11_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-012532 (BR36_TS11_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-012533 (BR36_TS11_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012534 (BR36_TS11_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012535 (BR36_TS12_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-012536 (BR36_TS12_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-012537 (BR36_TS12_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-012538 (BR36_TS12_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012539 (BR36_TS12_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-012450** (BR36_TS4_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-012450.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012450.json>))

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
      "AccountNumber": "353855024699884642361817",
      "CardDiscretionaryBlockData": "664193646398052566191424512519760670645724735749534",
      "EncryptedPINBlockData": "6878402FCF77991DF28DD72660443FE7CFB5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124501",
      "ApprovalNumber": "KCBRZX",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-012450.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012450.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 111 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>111</td><td>TC-012351 (step 2), TC-012353 (step 2), TC-012360 (step 2), TC-012368, TC-012369, TC-012370, TC-012393 (step 2), TC-012395 (step 2), TC-012402 (step 2), TC-012433 (step 2), TC-012435 (step 2), TC-012442 (step 2), TC-012450, TC-012451, TC-012452, TC-012453, TC-012454, TC-012455, TC-012456, TC-012456 (step 3), TC-012457, TC-012458, TC-012459, TC-012460, TC-012461, TC-012461 (step 2), TC-012462, TC-012463, TC-012464, TC-012465, TC-012466, TC-012468, TC-012469, TC-012470, TC-012471, TC-012472, TC-012473, TC-012474, TC-012474 (step 3), TC-012475, TC-012476, TC-012477, TC-012478, TC-012479, TC-012479 (step 2), TC-012480, TC-012481, TC-012482, TC-012483, TC-012484, TC-012485, TC-012486, TC-012487, TC-012488, TC-012489, TC-012490, TC-012491, TC-012492, TC-012492 (step 3), TC-012493, TC-012494, TC-012495, TC-012496, TC-012497, TC-012497 (step 2), TC-012498, TC-012499, TC-012500, TC-012501, TC-012502, TC-012503, TC-012504, TC-012505, TC-012506, TC-012507, TC-012507 (step 2), TC-012508, TC-012508 (step 2), TC-012509, TC-012511, TC-012512, TC-012513, TC-012514, TC-012514 (step 2), TC-012515, TC-012515 (step 2), TC-012516, TC-012517, TC-012518, TC-012519, TC-012520, TC-012521, TC-012521 (step 2), TC-012522, TC-012522 (step 2), TC-012523, TC-012524, TC-012525, TC-012526, TC-012527, TC-012528, TC-012530, TC-012531, TC-012532, TC-012533, TC-012534, TC-012535, TC-012536, TC-012537, TC-012538, TC-012539</td></tr></tbody></table>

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

**30 test cases · 33 test data files** (27 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 30 · `needs_client_input` 16 · `requires_review` 30<br>**Example:** **TC-012455**<br>**Test case IDs:** TC-012351, TC-012353, TC-012360, TC-012393, TC-012395, TC-012402, TC-012433, TC-012435, TC-012442, TC-012455..TC-012459, TC-012464, TC-012466, TC-012473..TC-012477, TC-012482, TC-012484, TC-012491..TC-012495, TC-012500, TC-012502<br>

<details><summary>All 30 test cases (ID - name)</summary>

• TC-012351 (BR36_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012353 (BR36_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012360 (BR36_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012393 (BR36_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012395 (BR36_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012402 (BR36_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012433 (BR36_TS3_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012435 (BR36_TS3_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012442 (BR36_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-012455** (BR36_TS4_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-012456 (BR36_TS4_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012457 (BR36_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012458 (BR36_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-012459 (BR36_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-012464 (BR36_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012466 (BR36_TS4_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-012473 (BR36_TS5_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-012474 (BR36_TS5_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012475 (BR36_TS5_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012476 (BR36_TS5_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-012477 (BR36_TS5_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-012482 (BR36_TS5_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012484 (BR36_TS5_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-012491 (BR36_TS6_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-012492 (BR36_TS6_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012493 (BR36_TS6_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-012494 (BR36_TS6_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-012495 (BR36_TS6_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-012500 (BR36_TS6_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012502 (BR36_TS6_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-019` · Medium

</td>
<td align="left" valign="top">

**A debit void or completion carries only the Account Number and the 4-digit expiration date, not the full track data.**<br><br>**Why this is a defect:** 2026-5 Appendix J states that previously authorized credit and debit transactions (voids and completions) can only pass the account number and expiration date.<br><br>**Effect:** Full track data is stored and resent against debit authorizer regulatory requirements.<br><br>**Fix:** Send only the 4-digit expiration date (YYMM) in Card Discretionary Block Data on debit voids and completions.<br><br>**Review:** ❌ confirmed - Debit voids/reversals and completions send 51 characters of card discretionary data although Appendix J (p.638) allows only the account number and expiration date.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-012455** (BR36_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-012455.step1.auth-only.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012455.step1.auth-only.json>))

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
      "AccountNumber": "460307327737033203211181",
      "CardDiscretionaryBlockData": "291987260479981466259464458903189177337304126381017",
      "EncryptedPINBlockData": "8089A2F4299BA0ED6CBF9A6F7BCC496A42AE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124551",
      "ApprovalNumber": "9JMW5H",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-012455.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012455.step2.completion.json>))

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
      "AccountNumber": "460307327737033203211181",
      "CardDiscretionaryBlockData": "291987260479981466259464458903189177337304126381017",  // ❌ ACTUAL "291987260479981466259464458903189177337304126381017" → ✅ EXPECTED: 2919  [D-LIF-019]
      "EncryptedPINBlockData": "7FDF0A58A36E1AB43BD4A4259D21A23B806E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124551",
      "ApprovalNumber": "1GKH9H",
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

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `291987260479981466259464458903189177337304126381017` ❌<br>• **Expected** = the 4-digit expiration date only (YYMM) ✅<br>• **Corrected value** = `2919`<br>• **Note**: completion at step 2: 51 characters of card discretionary data<br><br>**Check by hand:** [TD-TC-012455.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012455.step2.completion.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 33 occurrences of D-LIF-019 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>037444635580285633859320317007494858018750879861199</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012493 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>051208231745804385746540767888022126645747177542020</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012464 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>063287887883392369494450322444324326976247185721122</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012495 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>095810864983990801400459875095888211746749161990092</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012476 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>130872434125386889759038704396883502841941263363412</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012442 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>150845640153821516867285108136386071311363666146172</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012395 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>158600577029083167179018366674711391232683463704671</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012484 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>200531141733580206831770642157052589574491816072777</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012475 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>236370042775141420321991109412047995936450985744647</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012402 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>289597273285288485172634959301737538960689917437205</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012494 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>291987260479981466259464458903189177337304126381017</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012455 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>315828148531747877710080236201675132502963651958853</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012477 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>348526701917137902165379193356068149090158332262245</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012459 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>376733488586265105875895573372987532008230627224740</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012433 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>557482104823084234287768846926639353870661622195652</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-012492 (step 2), TC-012492 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>619544420741762768011810814181681158649507554569879</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012435 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>621544327214742989814320512834910122167732718781355</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012353 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>659754870850349979212752634329466391588680672163448</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012466 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>726534227831165489883125140555965996372959784466154</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012491 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>740522354534283570362831020531308805736277578952880</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012482 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>769234665342500291861053949696201780437187299138533</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-012456 (step 2), TC-012456 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>814484591167863823733636264361126423631847264589162</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012473 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>893270586908775278312831344594667451518514644206842</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012502 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>899029537466797740414443936346309923142651003943327</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012360 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>918945355812084342420253639877185451845052447217622</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012393 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>933665831383501137820954413733581735375232092485426</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012458 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>936710755426535990826543174048310459023158533565095</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012457 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>955658669685896762184347274992307605775843498042454</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012500 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>966838037495242495078235423266501736741640898355471</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-012474 (step 2), TC-012474 (step 3)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>987243559364417577674872934979215404461934966729266</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-012351 (step 2)</td></tr></tbody></table>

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-012455**<br>**Test case IDs:** TC-012351, TC-012353, TC-012360, TC-012455..TC-012459, TC-012464, TC-012466<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-012351 (BR36_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012353 (BR36_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012360 (BR36_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-012455** (BR36_TS4_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-012456 (BR36_TS4_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012457 (BR36_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-012458 (BR36_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-012459 (BR36_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-012464 (BR36_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012466 (BR36_TS4_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-012455** (BR36_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-012455.step1.auth-only.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012455.step1.auth-only.json>))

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
      "AccountNumber": "460307327737033203211181",
      "CardDiscretionaryBlockData": "291987260479981466259464458903189177337304126381017",
      "EncryptedPINBlockData": "8089A2F4299BA0ED6CBF9A6F7BCC496A42AE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124551",
      "ApprovalNumber": "9JMW5H",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-012455.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012455.step2.completion.json>))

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
      "AccountNumber": "460307327737033203211181",
      "CardDiscretionaryBlockData": "291987260479981466259464458903189177337304126381017",
      "EncryptedPINBlockData": "7FDF0A58A36E1AB43BD4A4259D21A23B806E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124551",
      "ApprovalNumber": "1GKH9H",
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-012455.step2.completion.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012455.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-012351 (step 2), TC-012353 (step 2), TC-012360 (step 2), TC-012455 (step 2), TC-012456 (step 2), TC-012456 (step 3), TC-012457 (step 2), TC-012458 (step 2), TC-012459 (step 2), TC-012464 (step 2), TC-012466 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-012336**<br>**Test case IDs:** TC-012336, TC-012381, TC-012420<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-012336** (BR36_TS1_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012381 (BR36_TS2_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012420 (BR36_TS3_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-012336** (BR36_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012336.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012336.json>))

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
      "AccountNumber": "640919326318861840338445",
      "CardDiscretionaryBlockData": "872945882734770454729325078466445415555645673089141",
      "EncryptedPINBlockData": "FB486405A53292E3AE7883BCECA5EE41CFB2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123361",
      "ApprovalNumber": "9QVHIL",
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
          "VariableInformation": "89359546"  // ❌ ACTUAL "89359546" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `89359546` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '89359546' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-012336.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012336.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>24549566</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-012381</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>89359546</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-012336</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>90480694</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-012420</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-012365**<br>**Test case IDs:** TC-012365, TC-012407, TC-012447<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-012365** (BR36_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012407 (BR36_TS2_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012447 (BR36_TS3_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-012365** (BR36_TS1_TC30) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012365.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012365.json>))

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
      "AccountNumber": "640919326318861840338445",
      "CardDiscretionaryBlockData": "872945882734770454729325078466445415555645673089141",
      "EncryptedPINBlockData": "FB486405A53292E3AE7883BCECA5EE41CFB2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123651",
      "ApprovalNumber": "9QVHIL",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-012365.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012365.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-012365, TC-012407, TC-012447</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-012331**<br>**Test case IDs:** TC-012331, TC-012376, TC-012415<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-012331** (BR36_TS1_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-012376 (BR36_TS2_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-012415 (BR36_TS3_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-012331** (BR36_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012331.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012331.json>))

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
      "AccountNumber": "640919326318861840338445",
      "CardDiscretionaryBlockData": "872945882734770454729325078466445415555645673089141",
      "EncryptedPINBlockData": "FB486405A53292E3AE7883BCECA5EE41CFB2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123311",
      "ApprovalNumber": "9QVHIL",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-012331.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012331.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>3</td><td>TC-012331, TC-012376, TC-012415</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-012431**<br>**Test case IDs:** TC-012431<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-012431** (BR36_TS3_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-012431** (BR36_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012431.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>))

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
      "AccountNumber": "482050257363853992020391",
      "CardDiscretionaryBlockData": "811948911762565525219611829166836858969309193785827",
      "EncryptedPINBlockData": "283C473FEC0F0ADFFD8906BF7B99409B8A6F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124311",
      "ApprovalNumber": "ZH2BJB",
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
      "TokenPANSuffix": "2458",  // ❌ ACTUAL "2458" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `2458` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-012431.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>2458</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-012431</td></tr></tbody></table>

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 4 · `requires_review` 6<br>**Example:** **TC-012507**<br>**Test case IDs:** TC-012507..TC-012508, TC-012514..TC-012515, TC-012521..TC-012522<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-012507** (BR36_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012508 (BR36_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012514 (BR36_TS8_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012515 (BR36_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012521 (BR36_TS9_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012522 (BR36_TS9_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-012507** (BR36_TS7_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-012507.step1.return.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012507.step1.return.json>))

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
      "AccountNumber": "891785894917237464822458",
      "CardDiscretionaryBlockData": "262442806651919569418369885612958539293211898761281",
      "EncryptedPINBlockData": "6A7649371089B493C079CD0E447D63095358",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "125071",
      "ApprovalNumber": "I90O36",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-012507.step2.void-return.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012507.step2.void-return.json>))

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
      "AccountNumber": "891785894917237464822458",
      "CardDiscretionaryBlockData": "262442806651919569418369885612958539293211898761281",
      "EncryptedPINBlockData": "81D84AAD372E8F1A5CB2F0F6F65321C38342",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "125071",
      "ApprovalNumber": "T8T1R2",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>6</td><td>TC-012507 (step 2), TC-012508 (step 2), TC-012514 (step 2), TC-012515 (step 2), TC-012521 (step 2), TC-012522 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011320Z` · 2026-12-13 01:13 UTC
