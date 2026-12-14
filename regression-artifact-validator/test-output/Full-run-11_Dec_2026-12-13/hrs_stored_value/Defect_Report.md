# Full-run-11_Dec - hrs_stored_value (BR56 BUYPASS ATL105 HRS Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/hrs_stored_value](<../../../Full-run-11_Dec/hrs_stored_value>) - BR `hrs_stored_value` (BR56 BUYPASS ATL105 HRS Stored Value, build `full-atl105-a56f01b76b`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

228 TCs (187 positive / 41 negative; 109 multi-step) · 377 test data files · 212 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 228; **status_reasons:** `pending_sme` 228 · `needs_client_input` 150 · `requires_review` 224 (of 228 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 224 of these test cases (status_reasons: `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224).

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

Rules on 100%: 377/377 test data files and 228/228 test cases evaluated by 112 rules; AI review: 25/25 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**8 defects** (7 test data · 1 test design · 0 BR / scenario) in 224 test cases and 373 test data files; High 5 · Medium 2 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>224</td><td>321</td></tr>
<tr><td>2</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>52</td><td>52</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>44</td><td>48</td></tr>
<tr><td>4</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>8</td><td>8</td></tr>
<tr><td>5</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>6</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>189</td><td>214</td></tr>
<tr><td>7</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>8</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**224 test cases · 321 test data files** (187 positive / 37 negative)<br>**DEV status of these test cases:** `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224<br>**Example:** **TC-016333**<br>**Test case IDs:** TC-016333..TC-016342, TC-016344..TC-016353, TC-016355..TC-016378, TC-016380..TC-016382, TC-016384..TC-016385, TC-016389..TC-016405, TC-016407, TC-016409, TC-016411..TC-016415, TC-016417..TC-016419, TC-016421..TC-016422, TC-016426..TC-016439, TC-016441..TC-016443, TC-016445..TC-016446, TC-016448..TC-016450, TC-016452..TC-016453, TC-016457..TC-016471, TC-016473..TC-016475, TC-016477..TC-016478, TC-016480..TC-016482, TC-016484..TC-016485, TC-016489..TC-016503, TC-016505..TC-016507, TC-016509..TC-016511, TC-016513..TC-016524, TC-016526..TC-016536, TC-016538..TC-016548, TC-016550..TC-016560, TC-016562..TC-016572, TC-016574..TC-016584, TC-016586..TC-016594<br>

<details><summary>All 224 test cases (ID - name)</summary>

• **TC-016333** (BR56_TS1_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016334 (BR56_TS1_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016335 (BR56_TS1_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016336 (BR56_TS1_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016337 (BR56_TS1_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016338 (BR56_TS1_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016339 (BR56_TS1_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016340 (BR56_TS1_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016341 (BR56_TS1_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016342 (BR56_TS1_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016344 (BR56_TS2_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016345 (BR56_TS2_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016346 (BR56_TS2_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016347 (BR56_TS2_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016348 (BR56_TS2_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016349 (BR56_TS2_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016350 (BR56_TS2_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016351 (BR56_TS2_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016352 (BR56_TS2_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016353 (BR56_TS2_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016355 (BR56_TS2_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016356 (BR56_TS3_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016357 (BR56_TS3_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016358 (BR56_TS3_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016359 (BR56_TS3_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016360 (BR56_TS3_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016361 (BR56_TS3_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016362 (BR56_TS3_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016363 (BR56_TS3_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016364 (BR56_TS3_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016365 (BR56_TS3_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016366 (BR56_TS3_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016367 (BR56_TS4_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016368 (BR56_TS4_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016369 (BR56_TS4_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016370 (BR56_TS4_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016371 (BR56_TS4_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016372 (BR56_TS4_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016373 (BR56_TS4_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016374 (BR56_TS4_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016375 (BR56_TS4_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016376 (BR56_TS4_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016377 (BR56_TS4_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016378 (BR56_TS5_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-016380 (BR56_TS5_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-016381 (BR56_TS5_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-016382 (BR56_TS5_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-016384 (BR56_TS5_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-016385 (BR56_TS5_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-016389 (BR56_TS5_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016390 (BR56_TS5_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-016391 (BR56_TS5_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-016392 (BR56_TS5_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-016393 (BR56_TS5_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-016394 (BR56_TS5_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016395 (BR56_TS5_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-016396 (BR56_TS5_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-016397 (BR56_TS5_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016398 (BR56_TS5_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016399 (BR56_TS5_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-016400 (BR56_TS5_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-016401 (BR56_TS5_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-016402 (BR56_TS5_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-016403 (BR56_TS5_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-016404 (BR56_TS5_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016405 (BR56_TS5_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016407 (BR56_TS5_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-016409 (BR56_TS5_TC25) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-016411 (BR56_TS5_TC26) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-016412 (BR56_TS5_TC27) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016413 (BR56_TS5_TC28) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016414 (BR56_TS5_TC29) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016415 (BR56_TS6_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016417 (BR56_TS6_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016418 (BR56_TS6_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016419 (BR56_TS6_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-016421 (BR56_TS6_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016422 (BR56_TS6_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-016426 (BR56_TS6_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-016427 (BR56_TS6_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-016428 (BR56_TS6_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-016429 (BR56_TS6_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016430 (BR56_TS6_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016431 (BR56_TS6_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016432 (BR56_TS6_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016433 (BR56_TS6_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016434 (BR56_TS6_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016435 (BR56_TS6_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-016436 (BR56_TS6_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016437 (BR56_TS6_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016438 (BR56_TS6_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016439 (BR56_TS6_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016441 (BR56_TS6_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016442 (BR56_TS6_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016443 (BR56_TS6_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016445 (BR56_TS6_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016446 (BR56_TS7_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016448 (BR56_TS7_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016449 (BR56_TS7_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016450 (BR56_TS7_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-016452 (BR56_TS7_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016453 (BR56_TS7_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-016457 (BR56_TS7_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-016458 (BR56_TS7_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-016459 (BR56_TS7_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-016460 (BR56_TS7_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-016461 (BR56_TS7_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016462 (BR56_TS7_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016463 (BR56_TS7_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016464 (BR56_TS7_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016465 (BR56_TS7_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016466 (BR56_TS7_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016467 (BR56_TS7_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-016468 (BR56_TS7_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016469 (BR56_TS7_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016470 (BR56_TS7_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016471 (BR56_TS7_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016473 (BR56_TS7_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016474 (BR56_TS7_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016475 (BR56_TS7_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016477 (BR56_TS7_TC25) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016478 (BR56_TS8_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016480 (BR56_TS8_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016481 (BR56_TS8_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016482 (BR56_TS8_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-016484 (BR56_TS8_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016485 (BR56_TS8_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-016489 (BR56_TS8_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-016490 (BR56_TS8_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-016491 (BR56_TS8_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-016492 (BR56_TS8_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-016493 (BR56_TS8_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016494 (BR56_TS8_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016495 (BR56_TS8_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016496 (BR56_TS8_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016497 (BR56_TS8_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016498 (BR56_TS8_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016499 (BR56_TS8_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-016500 (BR56_TS8_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016501 (BR56_TS8_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016502 (BR56_TS8_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016503 (BR56_TS8_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016505 (BR56_TS8_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016506 (BR56_TS8_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016507 (BR56_TS8_TC25) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016509 (BR56_TS8_TC26) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016510 (BR56_TS9_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016511 (BR56_TS9_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016513 (BR56_TS9_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-016514 (BR56_TS10_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016515 (BR56_TS10_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016516 (BR56_TS10_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016517 (BR56_TS11_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016518 (BR56_TS11_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016519 (BR56_TS11_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016520 (BR56_TS12_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016521 (BR56_TS12_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016522 (BR56_TS12_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016523 (BR56_TS13_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016524 (BR56_TS13_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016526 (BR56_TS14_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016527 (BR56_TS14_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016528 (BR56_TS14_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016529 (BR56_TS15_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-016530 (BR56_TS15_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016531 (BR56_TS15_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016532 (BR56_TS16_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016533 (BR56_TS16_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016534 (BR56_TS16_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016535 (BR56_TS17_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-016536 (BR56_TS17_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-016538 (BR56_TS18_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-016539 (BR56_TS18_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016540 (BR56_TS18_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016541 (BR56_TS19_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-016542 (BR56_TS19_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016543 (BR56_TS19_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016544 (BR56_TS20_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-016545 (BR56_TS20_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016546 (BR56_TS20_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016547 (BR56_TS21_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-016548 (BR56_TS21_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-016550 (BR56_TS22_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-016551 (BR56_TS22_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016552 (BR56_TS22_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016553 (BR56_TS23_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-016554 (BR56_TS23_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016555 (BR56_TS23_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016556 (BR56_TS24_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-016557 (BR56_TS24_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016558 (BR56_TS24_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016559 (BR56_TS25_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-016560 (BR56_TS25_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-016562 (BR56_TS26_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-016563 (BR56_TS26_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016564 (BR56_TS26_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-016565 (BR56_TS27_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-016566 (BR56_TS27_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016567 (BR56_TS27_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-016568 (BR56_TS28_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-016569 (BR56_TS28_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016570 (BR56_TS28_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-016571 (BR56_TS29_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-016572 (BR56_TS29_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-016574 (BR56_TS30_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-016575 (BR56_TS30_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016576 (BR56_TS30_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-016577 (BR56_TS31_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-016578 (BR56_TS31_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016579 (BR56_TS31_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-016580 (BR56_TS32_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-016581 (BR56_TS32_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016582 (BR56_TS32_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-016583 (BR56_TS33_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-016584 (BR56_TS33_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-016586 (BR56_TS34_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-016587 (BR56_TS34_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016588 (BR56_TS34_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016589 (BR56_TS35_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-016590 (BR56_TS35_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016591 (BR56_TS35_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016592 (BR56_TS36_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-016593 (BR56_TS36_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016594 (BR56_TS36_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-016333** (BR56_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016333.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016333.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "365976650182441058376186",
      "CardDiscretionaryBlockData": "655417446343680137887869946748823983931736350363034",
      "EncryptedPINBlockData": "9CC1D66D0717A9A8ED9379D47E5F57071274",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "163331",
      "ApprovalNumber": "RUD15P",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-016333.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016333.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 321 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-016467 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>9</td><td>TC-016529, TC-016530, TC-016531, TC-016565, TC-016566, TC-016567, TC-016577, TC-016578, TC-016579</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-016356, TC-016357, TC-016358, TC-016358 (step 2), TC-016359, TC-016359 (step 2), TC-016360, TC-016360 (step 2), TC-016360 (step 3), TC-016361, TC-016361 (step 2), TC-016362, TC-016362 (step 2), TC-016362 (step 3), TC-016362 (step 4), TC-016363, TC-016363 (step 2), TC-016364, TC-016364 (step 2), TC-016365, TC-016366, TC-016446, TC-016448, TC-016449, TC-016450, TC-016452, TC-016453, TC-016457, TC-016458, TC-016459, TC-016460, TC-016461, TC-016461 (step 2), TC-016462, TC-016462 (step 2), TC-016463, TC-016463 (step 2), TC-016463 (step 3), TC-016464, TC-016464 (step 2), TC-016464 (step 3), TC-016465, TC-016465 (step 2), TC-016466, TC-016466 (step 2), TC-016467, TC-016468, TC-016468 (step 2), TC-016468 (step 3), TC-016469, TC-016469 (step 2), TC-016470, TC-016470 (step 2), TC-016471, TC-016473, TC-016473 (step 2), TC-016474, TC-016475, TC-016477, TC-016517, TC-016518, TC-016519, TC-016541, TC-016542, TC-016543, TC-016553, TC-016554, TC-016555, TC-016589, TC-016590, TC-016591</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-016401 (step 2), TC-016435 (step 2), TC-016499 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>24</td><td>TC-016523, TC-016524, TC-016526, TC-016527, TC-016528, TC-016532, TC-016533, TC-016534, TC-016559, TC-016560, TC-016562, TC-016563, TC-016564, TC-016568, TC-016569, TC-016570, TC-016571, TC-016572, TC-016574, TC-016575, TC-016576, TC-016580, TC-016581, TC-016582</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>213</td><td>TC-016333, TC-016334, TC-016335, TC-016335 (step 2), TC-016336, TC-016336 (step 2), TC-016337, TC-016337 (step 2), TC-016337 (step 3), TC-016338, TC-016338 (step 2), TC-016339, TC-016339 (step 2), TC-016339 (step 3), TC-016339 (step 4), TC-016340, TC-016340 (step 2), TC-016341, TC-016341 (step 2), TC-016342, TC-016344, TC-016345, TC-016346, TC-016346 (step 2), TC-016347, TC-016347 (step 2), TC-016348, TC-016348 (step 2), TC-016348 (step 3), TC-016349, TC-016349 (step 2), TC-016350, TC-016350 (step 2), TC-016350 (step 3), TC-016350 (step 4), TC-016351, TC-016351 (step 2), TC-016352, TC-016352 (step 2), TC-016353, TC-016355, TC-016367, TC-016368, TC-016369, TC-016369 (step 2), TC-016370, TC-016370 (step 2), TC-016371, TC-016371 (step 2), TC-016371 (step 3), TC-016372, TC-016372 (step 2), TC-016373, TC-016373 (step 2), TC-016373 (step 3), TC-016373 (step 4), TC-016374, TC-016374 (step 2), TC-016375, TC-016375 (step 2), TC-016376, TC-016377, TC-016378, TC-016380, TC-016381, TC-016382, TC-016384, TC-016385, TC-016389, TC-016390, TC-016391, TC-016392, TC-016393, TC-016394, TC-016395, TC-016395 (step 2), TC-016396, TC-016396 (step 2), TC-016397, TC-016397 (step 2), TC-016397 (step 3), TC-016398, TC-016398 (step 2), TC-016398 (step 3), TC-016399, TC-016399 (step 2), TC-016400, TC-016400 (step 2), TC-016401, TC-016402, TC-016402 (step 2), TC-016402 (step 3), TC-016403, TC-016403 (step 2), TC-016404, TC-016404 (step 2), TC-016405, TC-016407, TC-016407 (step 2), TC-016409, TC-016411, TC-016412, TC-016413, TC-016414, TC-016415, TC-016417, TC-016418, TC-016419, TC-016421, TC-016422, TC-016426, TC-016427, TC-016428, TC-016429, TC-016429 (step 2), TC-016430, TC-016430 (step 2), TC-016431, TC-016431 (step 2), TC-016431 (step 3), TC-016432, TC-016432 (step 2), TC-016432 (step 3), TC-016433, TC-016433 (step 2), TC-016434, TC-016434 (step 2), TC-016435, TC-016436, TC-016436 (step 2), TC-016436 (step 3), TC-016437, TC-016437 (step 2), TC-016438, TC-016438 (step 2), TC-016439, TC-016441, TC-016441 (step 2), TC-016442, TC-016443, TC-016445, TC-016478, TC-016480, TC-016481, TC-016482, TC-016484, TC-016485, TC-016489, TC-016490, TC-016491, TC-016492, TC-016493, TC-016493 (step 2), TC-016494, TC-016494 (step 2), TC-016495, TC-016495 (step 2), TC-016495 (step 3), TC-016496, TC-016496 (step 2), TC-016496 (step 3), TC-016497, TC-016497 (step 2), TC-016498, TC-016498 (step 2), TC-016499, TC-016500, TC-016500 (step 2), TC-016500 (step 3), TC-016501, TC-016501 (step 2), TC-016502, TC-016502 (step 2), TC-016503, TC-016505, TC-016505 (step 2), TC-016506, TC-016507, TC-016509, TC-016510, TC-016511, TC-016513, TC-016513 (step 2), TC-016514, TC-016515, TC-016516, TC-016520, TC-016521, TC-016522, TC-016535, TC-016536, TC-016538, TC-016539, TC-016540, TC-016544, TC-016545, TC-016546, TC-016547, TC-016548, TC-016550, TC-016551, TC-016552, TC-016556, TC-016557, TC-016558, TC-016583, TC-016584, TC-016586, TC-016587, TC-016588, TC-016592, TC-016593, TC-016594</td></tr></tbody></table>

</details>

---

## Defect 2: Totals Request is sent without the merchant password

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

**52 test cases · 52 test data files** (52 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 37 · `requires_review` 52<br>**Example:** **TC-016340**<br>**Test case IDs:** TC-016340..TC-016342, TC-016351..TC-016353, TC-016363..TC-016365, TC-016374..TC-016376, TC-016403..TC-016405, TC-016437..TC-016439, TC-016469..TC-016471, TC-016501..TC-016503, TC-016511, TC-016515, TC-016518, TC-016521, TC-016524, TC-016527, TC-016530, TC-016533, TC-016536, TC-016539, TC-016542, TC-016545, TC-016548, TC-016551, TC-016554, TC-016557, TC-016560, TC-016563, TC-016566, TC-016569, TC-016572, TC-016575, TC-016578, TC-016581, TC-016584, TC-016587, TC-016590, TC-016593<br>

<details><summary>All 52 test cases (ID - name)</summary>

• **TC-016340** (BR56_TS1_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016341 (BR56_TS1_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016342 (BR56_TS1_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016351 (BR56_TS2_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016352 (BR56_TS2_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016353 (BR56_TS2_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016363 (BR56_TS3_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016364 (BR56_TS3_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016365 (BR56_TS3_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016374 (BR56_TS4_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016375 (BR56_TS4_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016376 (BR56_TS4_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016403 (BR56_TS5_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-016404 (BR56_TS5_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016405 (BR56_TS5_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016437 (BR56_TS6_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016438 (BR56_TS6_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016439 (BR56_TS6_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016469 (BR56_TS7_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016470 (BR56_TS7_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016471 (BR56_TS7_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016501 (BR56_TS8_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016502 (BR56_TS8_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016503 (BR56_TS8_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016511 (BR56_TS9_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016515 (BR56_TS10_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016518 (BR56_TS11_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016521 (BR56_TS12_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016524 (BR56_TS13_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016527 (BR56_TS14_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016530 (BR56_TS15_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016533 (BR56_TS16_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016536 (BR56_TS17_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-016539 (BR56_TS18_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016542 (BR56_TS19_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016545 (BR56_TS20_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016548 (BR56_TS21_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-016551 (BR56_TS22_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016554 (BR56_TS23_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016557 (BR56_TS24_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016560 (BR56_TS25_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-016563 (BR56_TS26_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016566 (BR56_TS27_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016569 (BR56_TS28_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016572 (BR56_TS29_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-016575 (BR56_TS30_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016578 (BR56_TS31_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016581 (BR56_TS32_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016584 (BR56_TS33_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-016587 (BR56_TS34_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016590 (BR56_TS35_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016593 (BR56_TS36_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-016340** (BR56_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016340.step1.purchase.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016340.step1.purchase.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "305850635502679299378859",
      "CardDiscretionaryBlockData": "956659137483302452838812932256536631221441437557294",
      "EncryptedPINBlockData": "366A0A1ED99F613585675964863A7A8D5A6B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "163401",
      "ApprovalNumber": "UWWHC1",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-016340.step2.reversal.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016340.step2.reversal.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "305850635502679299378859",
      "CardDiscretionaryBlockData": "956659137483302452838812932256536631221441437557294",
      "EncryptedPINBlockData": "DA2317503DD76F97798A6712AA68B614626C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "163401",
      "ApprovalNumber": "RADESK",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-016340.step3.totals.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016340.step3.totals.json>))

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
      "HardwareVersion": "M4GG6WBN",
      "SoftwareVersion": "2ZC3TYAH",
      "FirmwareVersion": "OXHDCSH9",
      "SequenceNumber": "163402",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-016340.step3.totals.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016340.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 52 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>52</td><td>TC-016340 (step 3), TC-016341 (step 3), TC-016342 (step 2), TC-016351 (step 3), TC-016352 (step 3), TC-016353 (step 2), TC-016363 (step 3), TC-016364 (step 3), TC-016365 (step 2), TC-016374 (step 3), TC-016375 (step 3), TC-016376 (step 2), TC-016403 (step 3), TC-016404 (step 3), TC-016405 (step 2), TC-016437 (step 3), TC-016438 (step 3), TC-016439 (step 2), TC-016469 (step 3), TC-016470 (step 3), TC-016471 (step 2), TC-016501 (step 3), TC-016502 (step 3), TC-016503 (step 2), TC-016511 (step 2), TC-016515 (step 2), TC-016518 (step 2), TC-016521 (step 2), TC-016524 (step 2), TC-016527 (step 2), TC-016530 (step 2), TC-016533 (step 2), TC-016536 (step 2), TC-016539 (step 2), TC-016542 (step 2), TC-016545 (step 2), TC-016548 (step 2), TC-016551 (step 2), TC-016554 (step 2), TC-016557 (step 2), TC-016560 (step 2), TC-016563 (step 2), TC-016566 (step 2), TC-016569 (step 2), TC-016572 (step 2), TC-016575 (step 2), TC-016578 (step 2), TC-016581 (step 2), TC-016584 (step 2), TC-016587 (step 2), TC-016590 (step 2), TC-016593 (step 2)</td></tr></tbody></table>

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 19 · `requires_review` 44<br>**Example:** **TC-016333**<br>**Test case IDs:** TC-016333..TC-016342, TC-016344..TC-016353, TC-016355..TC-016377, TC-016412<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-016333** (BR56_TS1_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016334 (BR56_TS1_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016335 (BR56_TS1_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016336 (BR56_TS1_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016337 (BR56_TS1_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016338 (BR56_TS1_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016339 (BR56_TS1_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016340 (BR56_TS1_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016341 (BR56_TS1_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016342 (BR56_TS1_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016344 (BR56_TS2_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016345 (BR56_TS2_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016346 (BR56_TS2_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016347 (BR56_TS2_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016348 (BR56_TS2_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016349 (BR56_TS2_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016350 (BR56_TS2_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016351 (BR56_TS2_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016352 (BR56_TS2_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016353 (BR56_TS2_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016355 (BR56_TS2_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016356 (BR56_TS3_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016357 (BR56_TS3_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016358 (BR56_TS3_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016359 (BR56_TS3_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016360 (BR56_TS3_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016361 (BR56_TS3_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016362 (BR56_TS3_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016363 (BR56_TS3_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016364 (BR56_TS3_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016365 (BR56_TS3_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016366 (BR56_TS3_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016367 (BR56_TS4_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016368 (BR56_TS4_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016369 (BR56_TS4_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016370 (BR56_TS4_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016371 (BR56_TS4_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016372 (BR56_TS4_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016373 (BR56_TS4_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016374 (BR56_TS4_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016375 (BR56_TS4_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016376 (BR56_TS4_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016377 (BR56_TS4_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016412 (BR56_TS5_TC27) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016333** (BR56_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016333.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016333.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "365976650182441058376186",
      "CardDiscretionaryBlockData": "655417446343680137887869946748823983931736350363034",
      "EncryptedPINBlockData": "9CC1D66D0717A9A8ED9379D47E5F57071274",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "163331",
      "ApprovalNumber": "RUD15P",  // ❌ ACTUAL "RUD15P" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `RUD15P` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-016333.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016333.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0RCOWV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016335</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>14TWX7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016349</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>24QPNB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016373</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2QRCBM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016346</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4PHK7G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016339</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5MSQE3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016362</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6Y25F5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016336</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7BOXQ8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016363</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7MESW6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016369</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7Q4Y95</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016337</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7R65T7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016338</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>94IMO1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016352</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9BIPQ8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016350</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AVC5G2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016360 (step 3)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B27F1A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016351</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FPPRKJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016412</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H5BI7R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016374</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HGLU17</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016376</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I03LJ3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016347</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I4RXMH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016372</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ID3WFF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016365</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J56U8Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016371</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JOSXPF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016358</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K7KC4D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016370</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LE9C0G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016348 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LPURRW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016348</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MUPPVM</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-016356, TC-016357, TC-016366</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NJZGCF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016341</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OBQW02</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016360</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OG2XWK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016359</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OO5HDH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016337 (step 3)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P8ELV9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016375</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PYOSAE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016342</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QGPFXE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016371 (step 3)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RUD15P</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-016333, TC-016334</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SHZGK2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016353</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SYGSKU</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-016344, TC-016345, TC-016355</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UWWHC1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016340</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V7F5VJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016364</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WAKC2B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016361</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YY5QL9</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-016367, TC-016368, TC-016377</td></tr></tbody></table>

</details>

---

## Defect 4: Card Label is not a listed code of four characters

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-016404**<br>**Test case IDs:** TC-016404, TC-016438, TC-016470, TC-016502, TC-016524, TC-016527, TC-016530, TC-016533<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-016404** (BR56_TS5_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016438 (BR56_TS6_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016470 (BR56_TS7_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016502 (BR56_TS8_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016524 (BR56_TS13_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016527 (BR56_TS14_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016530 (BR56_TS15_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016533 (BR56_TS16_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-016404** (BR56_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-016404.step1.auth-only.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016404.step1.auth-only.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "025626787886797251868318",
      "CardDiscretionaryBlockData": "916163926408208229338835059910993718729974787461729",
      "EncryptedPINBlockData": "5EBB8843DA257A8E1299C217782F9EB42C23",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "164041",
      "ApprovalNumber": "2ZHDZF",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-016404.step2.completion.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016404.step2.completion.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "025626787886797251868318",
      "CardDiscretionaryBlockData": "916163926408208229338835059910993718729974787461729",
      "EncryptedPINBlockData": "F6D695C27EBF031B895886A41ADF125C0C4C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "164041",
      "ApprovalNumber": "STZMZV",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-016404.step3.totals.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016404.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "HKLXF24C",
      "SoftwareVersion": "13VTGK1I",
      "FirmwareVersion": "BG665G2S",
      "SequenceNumber": "164042",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "7936",  // ❌ ACTUAL "7936" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `7936` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '7936' is not a Card Label code<br><br>**Check by hand:** [TD-TC-016404.step3.totals.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016404.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0196</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016530 (step 2)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0992</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016533 (step 2)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1874</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016502 (step 3)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2636</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016524 (step 2)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5944</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016438 (step 3)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>7936</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016404 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8198</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016527 (step 2)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8609</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-016470 (step 3)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016411**<br>**Test case IDs:** TC-016411, TC-016445, TC-016477, TC-016509<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016411** (BR56_TS5_TC26) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-016445 (BR56_TS6_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016477 (BR56_TS7_TC25) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016509 (BR56_TS8_TC26) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-016411** (BR56_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-016411.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016411.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "382241667659216266070909",
      "CardDiscretionaryBlockData": "655001206356735870368778251050752688197059451956027",
      "EncryptedPINBlockData": "0B4536E7DBDB07B3062AAC3AB0CF698E1AEE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "164111",
      "ApprovalNumber": "FPPRKJ",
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
          "VariableInformation": "0061"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-016411.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016411.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-016411, TC-016445, TC-016477, TC-016509</td></tr></tbody></table>

</details>

---

## Defect 6: Local Date and Local Time sent on a transaction that does not carry it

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

**189 test cases · 214 test data files** (155 positive / 34 negative)<br>**DEV status of these test cases:** `pending_sme` 189 · `needs_client_input` 130 · `requires_review` 189<br>**Example:** **TC-016378**<br>**Test case IDs:** TC-016335, TC-016340, TC-016346, TC-016351, TC-016358, TC-016363, TC-016369, TC-016374, TC-016378, TC-016380..TC-016382, TC-016384..TC-016385, TC-016389..TC-016405, TC-016407, TC-016409, TC-016411..TC-016415, TC-016417..TC-016419, TC-016421..TC-016422, TC-016426..TC-016439, TC-016441..TC-016443, TC-016445..TC-016446, TC-016448..TC-016450, TC-016452..TC-016453, TC-016457..TC-016471, TC-016473..TC-016475, TC-016477..TC-016478, TC-016480..TC-016482, TC-016484..TC-016485, TC-016489..TC-016503, TC-016505..TC-016507, TC-016509..TC-016511, TC-016513..TC-016524, TC-016526..TC-016536, TC-016538..TC-016548, TC-016550..TC-016560, TC-016562..TC-016572, TC-016574..TC-016584, TC-016586..TC-016594<br>

<details><summary>All 189 test cases (ID - name)</summary>

• TC-016335 (BR56_TS1_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016340 (BR56_TS1_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016346 (BR56_TS2_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016351 (BR56_TS2_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016358 (BR56_TS3_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016363 (BR56_TS3_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016369 (BR56_TS4_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016374 (BR56_TS4_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-016378** (BR56_TS5_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-016380 (BR56_TS5_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-016381 (BR56_TS5_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-016382 (BR56_TS5_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-016384 (BR56_TS5_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-016385 (BR56_TS5_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-016389 (BR56_TS5_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016390 (BR56_TS5_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-016391 (BR56_TS5_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-016392 (BR56_TS5_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-016393 (BR56_TS5_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-016394 (BR56_TS5_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016395 (BR56_TS5_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-016396 (BR56_TS5_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-016397 (BR56_TS5_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016398 (BR56_TS5_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016399 (BR56_TS5_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-016400 (BR56_TS5_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-016401 (BR56_TS5_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-016402 (BR56_TS5_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-016403 (BR56_TS5_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-016404 (BR56_TS5_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016405 (BR56_TS5_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016407 (BR56_TS5_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-016409 (BR56_TS5_TC25) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-016411 (BR56_TS5_TC26) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-016412 (BR56_TS5_TC27) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016413 (BR56_TS5_TC28) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016414 (BR56_TS5_TC29) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016415 (BR56_TS6_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016417 (BR56_TS6_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016418 (BR56_TS6_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016419 (BR56_TS6_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-016421 (BR56_TS6_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016422 (BR56_TS6_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-016426 (BR56_TS6_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-016427 (BR56_TS6_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-016428 (BR56_TS6_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-016429 (BR56_TS6_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016430 (BR56_TS6_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016431 (BR56_TS6_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016432 (BR56_TS6_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016433 (BR56_TS6_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016434 (BR56_TS6_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016435 (BR56_TS6_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-016436 (BR56_TS6_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016437 (BR56_TS6_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016438 (BR56_TS6_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016439 (BR56_TS6_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016441 (BR56_TS6_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016442 (BR56_TS6_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016443 (BR56_TS6_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016445 (BR56_TS6_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016446 (BR56_TS7_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016448 (BR56_TS7_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016449 (BR56_TS7_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016450 (BR56_TS7_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-016452 (BR56_TS7_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016453 (BR56_TS7_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-016457 (BR56_TS7_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-016458 (BR56_TS7_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-016459 (BR56_TS7_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-016460 (BR56_TS7_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-016461 (BR56_TS7_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016462 (BR56_TS7_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016463 (BR56_TS7_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016464 (BR56_TS7_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016465 (BR56_TS7_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016466 (BR56_TS7_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016467 (BR56_TS7_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-016468 (BR56_TS7_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016469 (BR56_TS7_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016470 (BR56_TS7_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016471 (BR56_TS7_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016473 (BR56_TS7_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016474 (BR56_TS7_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016475 (BR56_TS7_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016477 (BR56_TS7_TC25) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016478 (BR56_TS8_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016480 (BR56_TS8_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016481 (BR56_TS8_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016482 (BR56_TS8_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-016484 (BR56_TS8_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016485 (BR56_TS8_TC7) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-016489 (BR56_TS8_TC8) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-016490 (BR56_TS8_TC9) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-016491 (BR56_TS8_TC10) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-016492 (BR56_TS8_TC11) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-016493 (BR56_TS8_TC12) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016494 (BR56_TS8_TC13) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016495 (BR56_TS8_TC14) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016496 (BR56_TS8_TC15) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016497 (BR56_TS8_TC16) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016498 (BR56_TS8_TC17) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016499 (BR56_TS8_TC18) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-016500 (BR56_TS8_TC19) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016501 (BR56_TS8_TC20) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016502 (BR56_TS8_TC21) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016503 (BR56_TS8_TC22) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016505 (BR56_TS8_TC23) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016506 (BR56_TS8_TC24) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016507 (BR56_TS8_TC25) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016509 (BR56_TS8_TC26) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016510 (BR56_TS9_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016511 (BR56_TS9_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016513 (BR56_TS9_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-016514 (BR56_TS10_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016515 (BR56_TS10_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016516 (BR56_TS10_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016517 (BR56_TS11_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016518 (BR56_TS11_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016519 (BR56_TS11_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016520 (BR56_TS12_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016521 (BR56_TS12_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016522 (BR56_TS12_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016523 (BR56_TS13_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016524 (BR56_TS13_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016526 (BR56_TS14_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016527 (BR56_TS14_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016528 (BR56_TS14_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016529 (BR56_TS15_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-016530 (BR56_TS15_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016531 (BR56_TS15_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016532 (BR56_TS16_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016533 (BR56_TS16_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016534 (BR56_TS16_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016535 (BR56_TS17_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-016536 (BR56_TS17_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-016538 (BR56_TS18_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-016539 (BR56_TS18_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016540 (BR56_TS18_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016541 (BR56_TS19_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-016542 (BR56_TS19_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016543 (BR56_TS19_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016544 (BR56_TS20_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-016545 (BR56_TS20_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016546 (BR56_TS20_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016547 (BR56_TS21_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-016548 (BR56_TS21_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-016550 (BR56_TS22_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-016551 (BR56_TS22_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016552 (BR56_TS22_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016553 (BR56_TS23_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-016554 (BR56_TS23_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016555 (BR56_TS23_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016556 (BR56_TS24_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-016557 (BR56_TS24_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016558 (BR56_TS24_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016559 (BR56_TS25_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-016560 (BR56_TS25_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-016562 (BR56_TS26_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-016563 (BR56_TS26_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016564 (BR56_TS26_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-016565 (BR56_TS27_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-016566 (BR56_TS27_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016567 (BR56_TS27_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-016568 (BR56_TS28_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-016569 (BR56_TS28_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016570 (BR56_TS28_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-016571 (BR56_TS29_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-016572 (BR56_TS29_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-016574 (BR56_TS30_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-016575 (BR56_TS30_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016576 (BR56_TS30_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-016577 (BR56_TS31_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-016578 (BR56_TS31_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016579 (BR56_TS31_TC4) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-016580 (BR56_TS32_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-016581 (BR56_TS32_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016582 (BR56_TS32_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-016583 (BR56_TS33_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-016584 (BR56_TS33_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-016586 (BR56_TS34_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-016587 (BR56_TS34_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016588 (BR56_TS34_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016589 (BR56_TS35_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-016590 (BR56_TS35_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016591 (BR56_TS35_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016592 (BR56_TS36_TC1) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-016593 (BR56_TS36_TC2) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016594 (BR56_TS36_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-016378** (BR56_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-016378.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016378.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "382241667659216266070909",
      "CardDiscretionaryBlockData": "655001206356735870368778251050752688197059451956027",
      "EncryptedPINBlockData": "0B4536E7DBDB07B3062AAC3AB0CF698E1AEE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "163781",
      "ApprovalNumber": "FPPRKJ",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-016378.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016378.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 214 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>214</td><td>TC-016335 (step 2), TC-016340 (step 2), TC-016346 (step 2), TC-016351 (step 2), TC-016358 (step 2), TC-016363 (step 2), TC-016369 (step 2), TC-016374 (step 2), TC-016378, TC-016380, TC-016381, TC-016382, TC-016384, TC-016385, TC-016389, TC-016390, TC-016391, TC-016392, TC-016393, TC-016394, TC-016395, TC-016395 (step 2), TC-016396, TC-016397, TC-016397 (step 3), TC-016398, TC-016399, TC-016400, TC-016401, TC-016401 (step 2), TC-016402, TC-016402 (step 2), TC-016402 (step 3), TC-016403, TC-016403 (step 2), TC-016404, TC-016405, TC-016407, TC-016409, TC-016411, TC-016412, TC-016413, TC-016414, TC-016415, TC-016417, TC-016418, TC-016419, TC-016421, TC-016422, TC-016426, TC-016427, TC-016428, TC-016429, TC-016429 (step 2), TC-016430, TC-016431, TC-016431 (step 3), TC-016432, TC-016433, TC-016434, TC-016435, TC-016435 (step 2), TC-016436, TC-016436 (step 2), TC-016436 (step 3), TC-016437, TC-016437 (step 2), TC-016438, TC-016439, TC-016441, TC-016442, TC-016443, TC-016445, TC-016446, TC-016448, TC-016449, TC-016450, TC-016452, TC-016453, TC-016457, TC-016458, TC-016459, TC-016460, TC-016461, TC-016461 (step 2), TC-016462, TC-016463, TC-016463 (step 3), TC-016464, TC-016465, TC-016466, TC-016467, TC-016467 (step 2), TC-016468, TC-016468 (step 2), TC-016468 (step 3), TC-016469, TC-016469 (step 2), TC-016470, TC-016471, TC-016473, TC-016474, TC-016475, TC-016477, TC-016478, TC-016480, TC-016481, TC-016482, TC-016484, TC-016485, TC-016489, TC-016490, TC-016491, TC-016492, TC-016493, TC-016493 (step 2), TC-016494, TC-016495, TC-016495 (step 3), TC-016496, TC-016497, TC-016498, TC-016499, TC-016499 (step 2), TC-016500, TC-016500 (step 2), TC-016500 (step 3), TC-016501, TC-016501 (step 2), TC-016502, TC-016503, TC-016505, TC-016506, TC-016507, TC-016509, TC-016510, TC-016511, TC-016513, TC-016513 (step 2), TC-016514, TC-016515, TC-016516, TC-016517, TC-016518, TC-016519, TC-016520, TC-016521, TC-016522, TC-016523, TC-016524, TC-016526, TC-016527, TC-016528, TC-016529, TC-016530, TC-016531, TC-016532, TC-016533, TC-016534, TC-016535, TC-016536, TC-016538, TC-016539, TC-016540, TC-016541, TC-016542, TC-016543, TC-016544, TC-016545, TC-016546, TC-016547, TC-016548, TC-016550, TC-016551, TC-016552, TC-016553, TC-016554, TC-016555, TC-016556, TC-016557, TC-016558, TC-016559, TC-016560, TC-016562, TC-016563, TC-016564, TC-016565, TC-016566, TC-016567, TC-016568, TC-016569, TC-016570, TC-016571, TC-016572, TC-016574, TC-016575, TC-016576, TC-016577, TC-016578, TC-016579, TC-016580, TC-016581, TC-016582, TC-016583, TC-016584, TC-016586, TC-016587, TC-016588, TC-016589, TC-016590, TC-016591, TC-016592, TC-016593, TC-016594</td></tr></tbody></table>

</details>

---

## Defect 7: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-016384**<br>**Test case IDs:** TC-016384, TC-016452, TC-016484<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-016384** (BR56_TS5_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-016452 (BR56_TS7_TC5) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016484 (BR56_TS8_TC6) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-016384** (BR56_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-016384.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016384.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "382241667659216266070909",
      "CardDiscretionaryBlockData": "655001206356735870368778251050752688197059451956027",
      "EncryptedPINBlockData": "0B4536E7DBDB07B3062AAC3AB0CF698E1AEE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "163841",
      "ApprovalNumber": "FPPRKJ",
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
          "VariableInformation": "44038852"  // ❌ ACTUAL "44038852" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `44038852` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '44038852' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-016384.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016384.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>26002354</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016452</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>33494861</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016484</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>44038852</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016384</td></tr></tbody></table>

</details>

---

## Defect 8: Step message label does not match the transaction actually sent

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-016513**<br>**Test case IDs:** TC-016513<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-016513** (BR56_TS9_TC3) - BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016513** (BR56_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-016513.step1.return.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016513.step1.return.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "069954987676698087070090",
      "CardDiscretionaryBlockData": "497775579117399924732641310973080628511310664882832",
      "EncryptedPINBlockData": "94657A31B60F23BEFB1297E18172547613C5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "165131",
      "ApprovalNumber": "3WVF10",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-016513.step2.void-return.json](<../../../Full-run-11_Dec/hrs_stored_value/test_data/TD-TC-016513.step2.void-return.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "069954987676698087070090",
      "CardDiscretionaryBlockData": "497775579117399924732641310973080628511310664882832",
      "EncryptedPINBlockData": "4AE9CF5948C65957CCA72D190111749D798F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "165131",
      "ApprovalNumber": "MWX313",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/hrs_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-016513 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233023Z` · 2026-12-12 23:34 UTC
