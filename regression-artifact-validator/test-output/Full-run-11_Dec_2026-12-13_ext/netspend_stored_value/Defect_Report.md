# Full-run-11_Dec - netspend_stored_value (BR23 BUYPASS ATL105 NetSpend Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/netspend_stored_value](<../../../Full-run-11_Dec/netspend_stored_value>) - BR `netspend_stored_value` (BR23 BUYPASS ATL105 NetSpend Stored Value, build `full-atl105-cc3947dd7a`), validated only from this run's own files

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

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 228; **status_reasons:** `pending_sme` 228 · `needs_client_input` 150 · `requires_review` 224 (of 228 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 226 of these test cases (status_reasons: `pending_sme` 226 · `needs_client_input` 148 · `requires_review` 224).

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

Rules on 100%: 377/377 test data files and 228/228 test cases evaluated by 142 rules; AI review: 36/36 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**13 defects** (11 test data · 2 test design · 0 BR / scenario) in 226 test cases and 375 test data files; High 8 · Medium 4 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>112</td><td>161</td></tr>
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>52</td><td>52</td></tr>
<tr><td>4</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>44</td><td>48</td></tr>
<tr><td>5</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>8</td><td>8</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-PRG-014</code> Transaction type not supported for stored value card processing</td><td>Test design defect</td><td>High</td><td>3</td><td>0</td></tr>
<tr><td>9</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>189</td><td>214</td></tr>
<tr><td>10</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>12</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>13</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**224 test cases · 321 test data files** (187 positive / 37 negative)<br>**DEV status of these test cases:** `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224<br>**Example:** **TC-008420**<br>**Test case IDs:** TC-008420..TC-008429, TC-008431..TC-008440, TC-008442..TC-008465, TC-008467..TC-008469, TC-008471..TC-008472, TC-008476..TC-008492, TC-008494, TC-008496, TC-008498..TC-008502, TC-008504..TC-008506, TC-008508..TC-008509, TC-008513..TC-008526, TC-008528..TC-008530, TC-008532..TC-008533, TC-008535..TC-008537, TC-008539..TC-008540, TC-008544..TC-008558, TC-008560..TC-008562, TC-008564..TC-008565, TC-008567..TC-008569, TC-008571..TC-008572, TC-008576..TC-008590, TC-008592..TC-008594, TC-008596..TC-008598, TC-008600..TC-008611, TC-008613..TC-008623, TC-008625..TC-008635, TC-008637..TC-008647, TC-008649..TC-008659, TC-008661..TC-008671, TC-008673..TC-008681<br>

<details><summary>All 224 test cases (ID - name)</summary>

• **TC-008420** (BR23_TS1_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008421 (BR23_TS1_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008422 (BR23_TS1_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008423 (BR23_TS1_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008424 (BR23_TS1_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008425 (BR23_TS1_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008426 (BR23_TS1_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008427 (BR23_TS1_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008428 (BR23_TS1_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008429 (BR23_TS1_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008431 (BR23_TS2_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008432 (BR23_TS2_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008433 (BR23_TS2_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008434 (BR23_TS2_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008435 (BR23_TS2_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008436 (BR23_TS2_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008437 (BR23_TS2_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008438 (BR23_TS2_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008439 (BR23_TS2_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008440 (BR23_TS2_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008442 (BR23_TS2_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008443 (BR23_TS3_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008444 (BR23_TS3_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008445 (BR23_TS3_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008446 (BR23_TS3_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008447 (BR23_TS3_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008448 (BR23_TS3_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008449 (BR23_TS3_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008450 (BR23_TS3_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008451 (BR23_TS3_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008452 (BR23_TS3_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008453 (BR23_TS3_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008454 (BR23_TS4_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008455 (BR23_TS4_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008456 (BR23_TS4_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008457 (BR23_TS4_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008458 (BR23_TS4_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008459 (BR23_TS4_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008460 (BR23_TS4_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008461 (BR23_TS4_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008462 (BR23_TS4_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008463 (BR23_TS4_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008464 (BR23_TS4_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008465 (BR23_TS5_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008467 (BR23_TS5_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-008468 (BR23_TS5_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-008469 (BR23_TS5_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-008471 (BR23_TS5_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008472 (BR23_TS5_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-008476 (BR23_TS5_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-008477 (BR23_TS5_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-008478 (BR23_TS5_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-008479 (BR23_TS5_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-008480 (BR23_TS5_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-008481 (BR23_TS5_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-008482 (BR23_TS5_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-008483 (BR23_TS5_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-008484 (BR23_TS5_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008485 (BR23_TS5_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008486 (BR23_TS5_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-008487 (BR23_TS5_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-008488 (BR23_TS5_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-008489 (BR23_TS5_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-008490 (BR23_TS5_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008491 (BR23_TS5_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008492 (BR23_TS5_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008494 (BR23_TS5_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-008496 (BR23_TS5_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008498 (BR23_TS5_TC26) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008499 (BR23_TS5_TC27) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008500 (BR23_TS5_TC28) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008501 (BR23_TS5_TC29) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-008502 (BR23_TS6_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008504 (BR23_TS6_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008505 (BR23_TS6_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008506 (BR23_TS6_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008508 (BR23_TS6_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008509 (BR23_TS6_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008513 (BR23_TS6_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008514 (BR23_TS6_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008515 (BR23_TS6_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008516 (BR23_TS6_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008517 (BR23_TS6_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008518 (BR23_TS6_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008519 (BR23_TS6_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008520 (BR23_TS6_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008521 (BR23_TS6_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008522 (BR23_TS6_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008523 (BR23_TS6_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008524 (BR23_TS6_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008525 (BR23_TS6_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008526 (BR23_TS6_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008528 (BR23_TS6_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008529 (BR23_TS6_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008530 (BR23_TS6_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008532 (BR23_TS6_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008533 (BR23_TS7_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008535 (BR23_TS7_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008536 (BR23_TS7_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008537 (BR23_TS7_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008539 (BR23_TS7_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008540 (BR23_TS7_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008544 (BR23_TS7_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008545 (BR23_TS7_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008546 (BR23_TS7_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008547 (BR23_TS7_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-008548 (BR23_TS7_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008549 (BR23_TS7_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008550 (BR23_TS7_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008551 (BR23_TS7_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008552 (BR23_TS7_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008553 (BR23_TS7_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008554 (BR23_TS7_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008555 (BR23_TS7_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008556 (BR23_TS7_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008557 (BR23_TS7_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008558 (BR23_TS7_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008560 (BR23_TS7_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008561 (BR23_TS7_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008562 (BR23_TS7_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008564 (BR23_TS7_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008565 (BR23_TS8_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008567 (BR23_TS8_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008568 (BR23_TS8_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008569 (BR23_TS8_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008571 (BR23_TS8_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008572 (BR23_TS8_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008576 (BR23_TS8_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008577 (BR23_TS8_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008578 (BR23_TS8_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008579 (BR23_TS8_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-008580 (BR23_TS8_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008581 (BR23_TS8_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008582 (BR23_TS8_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008583 (BR23_TS8_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008584 (BR23_TS8_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008585 (BR23_TS8_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008586 (BR23_TS8_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008587 (BR23_TS8_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008588 (BR23_TS8_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008589 (BR23_TS8_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008590 (BR23_TS8_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008592 (BR23_TS8_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008593 (BR23_TS8_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008594 (BR23_TS8_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008596 (BR23_TS8_TC26) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008597 (BR23_TS9_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-008598 (BR23_TS9_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008600 (BR23_TS9_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-008601 (BR23_TS10_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008602 (BR23_TS10_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008603 (BR23_TS10_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008604 (BR23_TS11_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008605 (BR23_TS11_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008606 (BR23_TS11_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008607 (BR23_TS12_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008608 (BR23_TS12_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008609 (BR23_TS12_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008610 (BR23_TS13_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-008611 (BR23_TS13_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008613 (BR23_TS14_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-008614 (BR23_TS14_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008615 (BR23_TS14_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008616 (BR23_TS15_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-008617 (BR23_TS15_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008618 (BR23_TS15_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008619 (BR23_TS16_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-008620 (BR23_TS16_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008621 (BR23_TS16_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008622 (BR23_TS17_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-008623 (BR23_TS17_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008625 (BR23_TS18_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-008626 (BR23_TS18_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008627 (BR23_TS18_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008628 (BR23_TS19_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-008629 (BR23_TS19_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008630 (BR23_TS19_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008631 (BR23_TS20_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-008632 (BR23_TS20_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008633 (BR23_TS20_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008634 (BR23_TS21_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-008635 (BR23_TS21_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008637 (BR23_TS22_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-008638 (BR23_TS22_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008639 (BR23_TS22_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008640 (BR23_TS23_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-008641 (BR23_TS23_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008642 (BR23_TS23_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008643 (BR23_TS24_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-008644 (BR23_TS24_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008645 (BR23_TS24_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008646 (BR23_TS25_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-008647 (BR23_TS25_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008649 (BR23_TS26_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-008650 (BR23_TS26_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008651 (BR23_TS26_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008652 (BR23_TS27_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-008653 (BR23_TS27_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008654 (BR23_TS27_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008655 (BR23_TS28_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-008656 (BR23_TS28_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008657 (BR23_TS28_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008658 (BR23_TS29_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-008659 (BR23_TS29_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008661 (BR23_TS30_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-008662 (BR23_TS30_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008663 (BR23_TS30_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008664 (BR23_TS31_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-008665 (BR23_TS31_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008666 (BR23_TS31_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008667 (BR23_TS32_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-008668 (BR23_TS32_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008669 (BR23_TS32_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008670 (BR23_TS33_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-008671 (BR23_TS33_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008673 (BR23_TS34_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-008674 (BR23_TS34_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008675 (BR23_TS34_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008676 (BR23_TS35_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-008677 (BR23_TS35_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008678 (BR23_TS35_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008679 (BR23_TS36_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-008680 (BR23_TS36_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008681 (BR23_TS36_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-008420** (BR23_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008420.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008420.json>))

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
      "AccountNumber": "349997568083891366780806",
      "CardDiscretionaryBlockData": "599561715934979154512396571509463768239276753564988",
      "EncryptedPINBlockData": "8D80A2650DF4E51128C5CEDA9FADC3291066",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084201",
      "ApprovalNumber": "5Z8SJI",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-008420.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008420.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 321 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-008554 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>9</td><td>TC-008616, TC-008617, TC-008618, TC-008652, TC-008653, TC-008654, TC-008664, TC-008665, TC-008666</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-008443, TC-008444, TC-008445, TC-008445 (step 2), TC-008446, TC-008446 (step 2), TC-008447, TC-008447 (step 2), TC-008447 (step 3), TC-008448, TC-008448 (step 2), TC-008449, TC-008449 (step 2), TC-008449 (step 3), TC-008449 (step 4), TC-008450, TC-008450 (step 2), TC-008451, TC-008451 (step 2), TC-008452, TC-008453, TC-008533, TC-008535, TC-008536, TC-008537, TC-008539, TC-008540, TC-008544, TC-008545, TC-008546, TC-008547, TC-008548, TC-008548 (step 2), TC-008549, TC-008549 (step 2), TC-008550, TC-008550 (step 2), TC-008550 (step 3), TC-008551, TC-008551 (step 2), TC-008551 (step 3), TC-008552, TC-008552 (step 2), TC-008553, TC-008553 (step 2), TC-008554, TC-008555, TC-008555 (step 2), TC-008555 (step 3), TC-008556, TC-008556 (step 2), TC-008557, TC-008557 (step 2), TC-008558, TC-008560, TC-008560 (step 2), TC-008561, TC-008562, TC-008564, TC-008604, TC-008605, TC-008606, TC-008628, TC-008629, TC-008630, TC-008640, TC-008641, TC-008642, TC-008676, TC-008677, TC-008678</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-008488 (step 2), TC-008522 (step 2), TC-008586 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>24</td><td>TC-008610, TC-008611, TC-008613, TC-008614, TC-008615, TC-008619, TC-008620, TC-008621, TC-008646, TC-008647, TC-008649, TC-008650, TC-008651, TC-008655, TC-008656, TC-008657, TC-008658, TC-008659, TC-008661, TC-008662, TC-008663, TC-008667, TC-008668, TC-008669</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>213</td><td>TC-008420, TC-008421, TC-008422, TC-008422 (step 2), TC-008423, TC-008423 (step 2), TC-008424, TC-008424 (step 2), TC-008424 (step 3), TC-008425, TC-008425 (step 2), TC-008426, TC-008426 (step 2), TC-008426 (step 3), TC-008426 (step 4), TC-008427, TC-008427 (step 2), TC-008428, TC-008428 (step 2), TC-008429, TC-008431, TC-008432, TC-008433, TC-008433 (step 2), TC-008434, TC-008434 (step 2), TC-008435, TC-008435 (step 2), TC-008435 (step 3), TC-008436, TC-008436 (step 2), TC-008437, TC-008437 (step 2), TC-008437 (step 3), TC-008437 (step 4), TC-008438, TC-008438 (step 2), TC-008439, TC-008439 (step 2), TC-008440, TC-008442, TC-008454, TC-008455, TC-008456, TC-008456 (step 2), TC-008457, TC-008457 (step 2), TC-008458, TC-008458 (step 2), TC-008458 (step 3), TC-008459, TC-008459 (step 2), TC-008460, TC-008460 (step 2), TC-008460 (step 3), TC-008460 (step 4), TC-008461, TC-008461 (step 2), TC-008462, TC-008462 (step 2), TC-008463, TC-008464, TC-008465, TC-008467, TC-008468, TC-008469, TC-008471, TC-008472, TC-008476, TC-008477, TC-008478, TC-008479, TC-008480, TC-008481, TC-008482, TC-008482 (step 2), TC-008483, TC-008483 (step 2), TC-008484, TC-008484 (step 2), TC-008484 (step 3), TC-008485, TC-008485 (step 2), TC-008485 (step 3), TC-008486, TC-008486 (step 2), TC-008487, TC-008487 (step 2), TC-008488, TC-008489, TC-008489 (step 2), TC-008489 (step 3), TC-008490, TC-008490 (step 2), TC-008491, TC-008491 (step 2), TC-008492, TC-008494, TC-008494 (step 2), TC-008496, TC-008498, TC-008499, TC-008500, TC-008501, TC-008502, TC-008504, TC-008505, TC-008506, TC-008508, TC-008509, TC-008513, TC-008514, TC-008515, TC-008516, TC-008516 (step 2), TC-008517, TC-008517 (step 2), TC-008518, TC-008518 (step 2), TC-008518 (step 3), TC-008519, TC-008519 (step 2), TC-008519 (step 3), TC-008520, TC-008520 (step 2), TC-008521, TC-008521 (step 2), TC-008522, TC-008523, TC-008523 (step 2), TC-008523 (step 3), TC-008524, TC-008524 (step 2), TC-008525, TC-008525 (step 2), TC-008526, TC-008528, TC-008528 (step 2), TC-008529, TC-008530, TC-008532, TC-008565, TC-008567, TC-008568, TC-008569, TC-008571, TC-008572, TC-008576, TC-008577, TC-008578, TC-008579, TC-008580, TC-008580 (step 2), TC-008581, TC-008581 (step 2), TC-008582, TC-008582 (step 2), TC-008582 (step 3), TC-008583, TC-008583 (step 2), TC-008583 (step 3), TC-008584, TC-008584 (step 2), TC-008585, TC-008585 (step 2), TC-008586, TC-008587, TC-008587 (step 2), TC-008587 (step 3), TC-008588, TC-008588 (step 2), TC-008589, TC-008589 (step 2), TC-008590, TC-008592, TC-008592 (step 2), TC-008593, TC-008594, TC-008596, TC-008597, TC-008598, TC-008600, TC-008600 (step 2), TC-008601, TC-008602, TC-008603, TC-008607, TC-008608, TC-008609, TC-008622, TC-008623, TC-008625, TC-008626, TC-008627, TC-008631, TC-008632, TC-008633, TC-008634, TC-008635, TC-008637, TC-008638, TC-008639, TC-008643, TC-008644, TC-008645, TC-008670, TC-008671, TC-008673, TC-008674, TC-008675, TC-008679, TC-008680, TC-008681</td></tr></tbody></table>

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

**112 test cases · 161 test data files** (95 positive / 17 negative)<br>**DEV status of these test cases:** `pending_sme` 112 · `needs_client_input` 59 · `requires_review` 110<br>**Example:** **TC-008431**<br>**Test case IDs:** TC-008420..TC-008429, TC-008431..TC-008440, TC-008442, TC-008465, TC-008467..TC-008469, TC-008471..TC-008472, TC-008476..TC-008492, TC-008494, TC-008496, TC-008498..TC-008502, TC-008504..TC-008506, TC-008508..TC-008509, TC-008513..TC-008526, TC-008528..TC-008530, TC-008532, TC-008597..TC-008598, TC-008600..TC-008603, TC-008610..TC-008611, TC-008613..TC-008615, TC-008622..TC-008623, TC-008625..TC-008627, TC-008634..TC-008635, TC-008637..TC-008639, TC-008646..TC-008647, TC-008649..TC-008651, TC-008658..TC-008659, TC-008661..TC-008663, TC-008670..TC-008671, TC-008673..TC-008675, TC-008684..TC-008685<br>

<details><summary>All 112 test cases (ID - name)</summary>

• TC-008420 (BR23_TS1_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008421 (BR23_TS1_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008422 (BR23_TS1_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008423 (BR23_TS1_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008424 (BR23_TS1_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008425 (BR23_TS1_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008426 (BR23_TS1_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008427 (BR23_TS1_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008428 (BR23_TS1_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008429 (BR23_TS1_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• **TC-008431** (BR23_TS2_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008432 (BR23_TS2_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008433 (BR23_TS2_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008434 (BR23_TS2_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008435 (BR23_TS2_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008436 (BR23_TS2_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008437 (BR23_TS2_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008438 (BR23_TS2_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008439 (BR23_TS2_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008440 (BR23_TS2_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008442 (BR23_TS2_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008465 (BR23_TS5_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008467 (BR23_TS5_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-008468 (BR23_TS5_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-008469 (BR23_TS5_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-008471 (BR23_TS5_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008472 (BR23_TS5_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-008476 (BR23_TS5_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-008477 (BR23_TS5_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-008478 (BR23_TS5_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-008479 (BR23_TS5_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-008480 (BR23_TS5_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-008481 (BR23_TS5_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-008482 (BR23_TS5_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-008483 (BR23_TS5_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-008484 (BR23_TS5_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008485 (BR23_TS5_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008486 (BR23_TS5_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-008487 (BR23_TS5_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-008488 (BR23_TS5_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-008489 (BR23_TS5_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-008490 (BR23_TS5_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008491 (BR23_TS5_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008492 (BR23_TS5_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008494 (BR23_TS5_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-008496 (BR23_TS5_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008498 (BR23_TS5_TC26) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008499 (BR23_TS5_TC27) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008500 (BR23_TS5_TC28) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008501 (BR23_TS5_TC29) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-008502 (BR23_TS6_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008504 (BR23_TS6_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008505 (BR23_TS6_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008506 (BR23_TS6_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008508 (BR23_TS6_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008509 (BR23_TS6_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008513 (BR23_TS6_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008514 (BR23_TS6_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008515 (BR23_TS6_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008516 (BR23_TS6_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008517 (BR23_TS6_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008518 (BR23_TS6_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008519 (BR23_TS6_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008520 (BR23_TS6_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008521 (BR23_TS6_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008522 (BR23_TS6_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008523 (BR23_TS6_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008524 (BR23_TS6_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008525 (BR23_TS6_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008526 (BR23_TS6_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008528 (BR23_TS6_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008529 (BR23_TS6_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008530 (BR23_TS6_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008532 (BR23_TS6_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008597 (BR23_TS9_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-008598 (BR23_TS9_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008600 (BR23_TS9_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-008601 (BR23_TS10_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008602 (BR23_TS10_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008603 (BR23_TS10_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008610 (BR23_TS13_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-008611 (BR23_TS13_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008613 (BR23_TS14_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-008614 (BR23_TS14_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008615 (BR23_TS14_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008622 (BR23_TS17_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-008623 (BR23_TS17_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008625 (BR23_TS18_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-008626 (BR23_TS18_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008627 (BR23_TS18_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008634 (BR23_TS21_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-008635 (BR23_TS21_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008637 (BR23_TS22_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-008638 (BR23_TS22_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008639 (BR23_TS22_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008646 (BR23_TS25_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-008647 (BR23_TS25_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008649 (BR23_TS26_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-008650 (BR23_TS26_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008651 (BR23_TS26_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008658 (BR23_TS29_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-008659 (BR23_TS29_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008661 (BR23_TS30_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-008662 (BR23_TS30_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008663 (BR23_TS30_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008670 (BR23_TS33_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-008671 (BR23_TS33_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008673 (BR23_TS34_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-008674 (BR23_TS34_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008675 (BR23_TS34_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008684 (BR23_TS29_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card Required field Terminal Identifier omitted → declined<br>• TC-008685 (BR23_TS33_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-008431** (BR23_TS2_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008431.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008431.json>))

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
      "AccountNumber": "795143005855784331618709",
      "CardDiscretionaryBlockData": "762146740288838845030366630090463939282888472767330",  // ❌ ACTUAL "762146740288838845030366630090463939282888472767330" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "D2C8475A076C4A2ED56ED2D8D02BD8FC86A0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084311",
      "ApprovalNumber": "67FD81",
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
          "VariableInformation": "911"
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `762146740288838845030366630090463939282888472767330` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-008431.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008431.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 161 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>015589927199088875047373631709040951398603409016501</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008650</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>016449942904945796250639984973079709628502801583247</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-008437, TC-008437 (step 2), TC-008437 (step 3), TC-008437 (step 4)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>019159015279301423414383458468385543951928564636914</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008520, TC-008520 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>028093845810235248198698915111822258088456145938580</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008597</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>040203674758876504589036497107900683346197346454726</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008490, TC-008490 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>054601469493249933821518890042406866322589500807060</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008484, TC-008484 (step 2), TC-008484 (step 3)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>069032958456101697097631718318886653061781779105850</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008673, TC-008675</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>103822535446214313857946418320567231154512528546443</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008434, TC-008434 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>126917863730912096854856287787316371939036048142179</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008517, TC-008517 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>134795904156271249763408186736584101026796065308445</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008489, TC-008489 (step 2), TC-008489 (step 3)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>139913021555180318188468418943157083526249669781483</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008634</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>140775118499444834336021029857343654660773988157297</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008518, TC-008518 (step 2), TC-008518 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>159892104394608545209370983339498139978786594438737</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008658</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>202989689029549097659259125726040290018141423034148</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008487, TC-008487 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>203742645543446219126707220842772190709847985069400</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008485, TC-008485 (step 2), TC-008485 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>211255886736280357280077340868414370543747849856124</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008521, TC-008521 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>221360554005012319850691255856741834311808819823752</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008494, TC-008494 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>252912268625466921600505896225851590205200373972730</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008522</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>265610003294498019972868705590004328975772179300003</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008528, TC-008528 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>286295787204535979685413621958410085438988904784259</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008486, TC-008486 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>314879799623100817333236485439972747960665636322337</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008423, TC-008423 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>330054658504434063031149331858023415618079652833186</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008646</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>336475993689468045980359377890257565642264822975311</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008622</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>401121152505457970652722571100787684092031311671151</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008600, TC-008600 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>406299686982412158411166444646157306064779958453020</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008611</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>409153186893265695770839146325522048983907431245809</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008499</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>423021326516534615983913884581236606702860033892803</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008435, TC-008435 (step 2), TC-008435 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>431012407490358309522164474314387404295068521740542</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008662</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>433912081862768848797831298996712664457914234729939</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008525, TC-008525 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>452331187988615479760709160715914047096265022258303</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008501</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>463033566338097072996058206415529693228114915091258</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008670</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>465576293157156944366076921425050448477383328424158</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008602</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>469918347022697570879916522875251966989391385700997</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008637, TC-008639</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>475558817372704701455187854888766812613405125984274</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008436, TC-008436 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>477704202211254963506859578466877071172900994052134</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008492</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>494277144061549612389828507322674884334362504367228</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008491, TC-008491 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>506277528224101246547964868878007039450664106252576</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008626</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>542244016416142968820411909595195053453467048314327</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008623</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>543000114732706630099943136130289044085237121856150</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008522 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>555281182596464245816207983988489502709678819662501</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008488 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>559520174182677726141080866538458089089851241061500</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008671</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>561244115914961470211811659305827894730026116895881</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-008426, TC-008426 (step 2), TC-008426 (step 3), TC-008426 (step 4)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>585806712907781104027132100253771120569874650594474</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008428, TC-008428 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>590642502621823921027437621583227093276525561263477</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008433, TC-008433 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>599561715934979154512396571509463768239276753564988</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008420, TC-008421</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>613206979855518212796688746710740857396009448694469</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-008465, TC-008467, TC-008468, TC-008469, TC-008471, TC-008472, TC-008476, TC-008477, TC-008478, TC-008479, TC-008480, TC-008481, TC-008496, TC-008498</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>623707271931940458101168268453441022601827564992608</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008516, TC-008516 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>638543076308260690599848755450083648954409717243217</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008438, TC-008438 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>640293044143551599609517989918977011159398430638574</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008659</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>644963845545652990395841784264652915703967429048384</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008685</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>696810622692556869293195921508689380272779653743483</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008523, TC-008523 (step 2), TC-008523 (step 3)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>700401258399445457051645786107318210876775488502838</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008635</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>701443126792664330411504228209226263504615477533392</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008598</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>725003232520134085691484208990541243413435441985019</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008613, TC-008615</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>750812746877252639072383858747073746031905705667172</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-008502, TC-008504, TC-008505, TC-008506, TC-008508, TC-008509, TC-008513, TC-008514, TC-008515, TC-008529, TC-008530, TC-008532</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>762146740288838845030366630090463939282888472767330</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008431, TC-008432, TC-008442</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>773471058136599053307610493162834131577613664640033</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008674</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>775603548613564441092565068553915442549795703711446</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008424, TC-008424 (step 2), TC-008424 (step 3)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>788487562765575003328340198079404961080279478672970</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008649, TC-008651</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>788740039376879478640595804515198445806304445298366</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008429</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>802352890725870827981461180530347501509066102829934</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008439, TC-008439 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>808564538314850563109706846342390026094927368837949</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008684</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>811633845435928106143380536664639527391591144319857</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008427, TC-008427 (step 2)</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>811755312079979608400263113704512734494787765984485</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008601, TC-008603</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>825603318128094629927874360309681635187250217095284</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008524, TC-008524 (step 2)</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>831481025774020681696774606867893186957393246206475</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008440</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>854120336202132559887152477919527357943748827953406</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008519, TC-008519 (step 2), TC-008519 (step 3)</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>855218278810641546089373474068064707467786072102006</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008422, TC-008422 (step 2)</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>876052870727153303198231360804490373904350214881358</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008647</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>887812141034133736983877270927490582916791684361862</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008483, TC-008483 (step 2)</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>896826041217765617630815571108470172091703586761450</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008614</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>899999171169857870225570662945250144742172066770322</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008425, TC-008425 (step 2)</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>918735769425171329932647015335974936698285340173185</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008661, TC-008663</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>919892741853573421554689383822865995841335993578948</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008625, TC-008627</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>924867208877748706942189846905918148613691303318821</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008488</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>960568284937356707544912709434698158220035440250623</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008500</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>969497547228704180930703900348057081511254478274845</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008526</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>973274927463992309333072331400705784463942056430408</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008482, TC-008482 (step 2)</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>989681295422864994645844526922143381719548955850358</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008638</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>996569904737559455092369668668419433747398507551224</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008610</td></tr></tbody></table>

</details>

---

## Defect 3: Totals Request is sent without the merchant password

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

**52 test cases · 52 test data files** (52 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 37 · `requires_review` 52<br>**Example:** **TC-008427**<br>**Test case IDs:** TC-008427..TC-008429, TC-008438..TC-008440, TC-008450..TC-008452, TC-008461..TC-008463, TC-008490..TC-008492, TC-008524..TC-008526, TC-008556..TC-008558, TC-008588..TC-008590, TC-008598, TC-008602, TC-008605, TC-008608, TC-008611, TC-008614, TC-008617, TC-008620, TC-008623, TC-008626, TC-008629, TC-008632, TC-008635, TC-008638, TC-008641, TC-008644, TC-008647, TC-008650, TC-008653, TC-008656, TC-008659, TC-008662, TC-008665, TC-008668, TC-008671, TC-008674, TC-008677, TC-008680<br>

<details><summary>All 52 test cases (ID - name)</summary>

• **TC-008427** (BR23_TS1_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008428 (BR23_TS1_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008429 (BR23_TS1_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008438 (BR23_TS2_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008439 (BR23_TS2_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008440 (BR23_TS2_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008450 (BR23_TS3_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008451 (BR23_TS3_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008452 (BR23_TS3_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008461 (BR23_TS4_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008462 (BR23_TS4_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008463 (BR23_TS4_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008490 (BR23_TS5_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008491 (BR23_TS5_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008492 (BR23_TS5_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008524 (BR23_TS6_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008525 (BR23_TS6_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008526 (BR23_TS6_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008556 (BR23_TS7_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008557 (BR23_TS7_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008558 (BR23_TS7_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008588 (BR23_TS8_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008589 (BR23_TS8_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008590 (BR23_TS8_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008598 (BR23_TS9_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008602 (BR23_TS10_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008605 (BR23_TS11_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008608 (BR23_TS12_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008611 (BR23_TS13_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008614 (BR23_TS14_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008617 (BR23_TS15_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008620 (BR23_TS16_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008623 (BR23_TS17_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008626 (BR23_TS18_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008629 (BR23_TS19_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008632 (BR23_TS20_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008635 (BR23_TS21_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008638 (BR23_TS22_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008641 (BR23_TS23_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008644 (BR23_TS24_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008647 (BR23_TS25_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008650 (BR23_TS26_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008653 (BR23_TS27_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008656 (BR23_TS28_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008659 (BR23_TS29_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008662 (BR23_TS30_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008665 (BR23_TS31_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008668 (BR23_TS32_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008671 (BR23_TS33_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008674 (BR23_TS34_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008677 (BR23_TS35_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008680 (BR23_TS36_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-008427** (BR23_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008427.step1.purchase.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008427.step1.purchase.json>))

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
      "AccountNumber": "303272326545095700347152",
      "CardDiscretionaryBlockData": "811633845435928106143380536664639527391591144319857",
      "EncryptedPINBlockData": "B7EE9702A24180E92D356F7491FE4C92DA33",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084271",
      "ApprovalNumber": "SGOR59",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-008427.step2.reversal.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008427.step2.reversal.json>))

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
      "AccountNumber": "303272326545095700347152",
      "CardDiscretionaryBlockData": "811633845435928106143380536664639527391591144319857",
      "EncryptedPINBlockData": "1D8C5E6004A254E278B295373AB5387B8129",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084271",
      "ApprovalNumber": "YSUIR8",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-008427.step3.totals.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008427.step3.totals.json>))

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
      "HardwareVersion": "K0ASPBL9",
      "SoftwareVersion": "2ILQE5YF",
      "FirmwareVersion": "7KBRLH7K",
      "SequenceNumber": "084272",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-008427.step3.totals.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008427.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 52 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>52</td><td>TC-008427 (step 3), TC-008428 (step 3), TC-008429 (step 2), TC-008438 (step 3), TC-008439 (step 3), TC-008440 (step 2), TC-008450 (step 3), TC-008451 (step 3), TC-008452 (step 2), TC-008461 (step 3), TC-008462 (step 3), TC-008463 (step 2), TC-008490 (step 3), TC-008491 (step 3), TC-008492 (step 2), TC-008524 (step 3), TC-008525 (step 3), TC-008526 (step 2), TC-008556 (step 3), TC-008557 (step 3), TC-008558 (step 2), TC-008588 (step 3), TC-008589 (step 3), TC-008590 (step 2), TC-008598 (step 2), TC-008602 (step 2), TC-008605 (step 2), TC-008608 (step 2), TC-008611 (step 2), TC-008614 (step 2), TC-008617 (step 2), TC-008620 (step 2), TC-008623 (step 2), TC-008626 (step 2), TC-008629 (step 2), TC-008632 (step 2), TC-008635 (step 2), TC-008638 (step 2), TC-008641 (step 2), TC-008644 (step 2), TC-008647 (step 2), TC-008650 (step 2), TC-008653 (step 2), TC-008656 (step 2), TC-008659 (step 2), TC-008662 (step 2), TC-008665 (step 2), TC-008668 (step 2), TC-008671 (step 2), TC-008674 (step 2), TC-008677 (step 2), TC-008680 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 4: Approval Number sent on an original purchase request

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 19 · `requires_review` 44<br>**Example:** **TC-008420**<br>**Test case IDs:** TC-008420..TC-008429, TC-008431..TC-008440, TC-008442..TC-008464, TC-008499<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-008420** (BR23_TS1_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008421 (BR23_TS1_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008422 (BR23_TS1_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008423 (BR23_TS1_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008424 (BR23_TS1_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008425 (BR23_TS1_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008426 (BR23_TS1_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008427 (BR23_TS1_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008428 (BR23_TS1_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008429 (BR23_TS1_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008431 (BR23_TS2_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008432 (BR23_TS2_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008433 (BR23_TS2_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008434 (BR23_TS2_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008435 (BR23_TS2_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008436 (BR23_TS2_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008437 (BR23_TS2_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008438 (BR23_TS2_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008439 (BR23_TS2_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008440 (BR23_TS2_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008442 (BR23_TS2_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008443 (BR23_TS3_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008444 (BR23_TS3_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008445 (BR23_TS3_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008446 (BR23_TS3_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008447 (BR23_TS3_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008448 (BR23_TS3_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008449 (BR23_TS3_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008450 (BR23_TS3_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008451 (BR23_TS3_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008452 (BR23_TS3_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008453 (BR23_TS3_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008454 (BR23_TS4_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008455 (BR23_TS4_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008456 (BR23_TS4_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008457 (BR23_TS4_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008458 (BR23_TS4_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008459 (BR23_TS4_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008460 (BR23_TS4_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008461 (BR23_TS4_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008462 (BR23_TS4_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008463 (BR23_TS4_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008464 (BR23_TS4_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008499 (BR23_TS5_TC27) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-008420** (BR23_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008420.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008420.json>))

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
      "AccountNumber": "349997568083891366780806",
      "CardDiscretionaryBlockData": "599561715934979154512396571509463768239276753564988",
      "EncryptedPINBlockData": "8D80A2650DF4E51128C5CEDA9FADC3291066",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084201",
      "ApprovalNumber": "5Z8SJI",  // ❌ ACTUAL "5Z8SJI" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `5Z8SJI` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-008420.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008420.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>13V7HY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008446</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1HWN2Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008447</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2833KF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008438</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3M1T29</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008452</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5RCQZT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008433</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5Z8SJI</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-008420, TC-008421</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>67FD81</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008431, TC-008432, TC-008442</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7QIB2C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008458 (step 3)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>83RO4A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008424 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>84F3RC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008460</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AW93J4</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008454, TC-008455, TC-008464</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B9Y5ST</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008447 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C8845P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008439</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CAIERB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008499</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CLAKP4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008463</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DJ2QJB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008440</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FJOJLT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008457</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G1W6J9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008458</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GBVX60</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008451</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H5OW9S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008449</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H6KK47</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008456</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IFC4C0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008445</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K3ONQE</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008443, TC-008444, TC-008453</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KQ8FHZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008450</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MXLCXU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008461</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N2W0JF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008429</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NY2SSK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008426</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O2HK4M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008423</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OLNW1K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008422</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PDLS1L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008424</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PJBXJP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008448</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PPRF91</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008425</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QYR5Z6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008462</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RPMAWS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008435 (step 3)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SGOR59</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008427</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SW7ZYL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008435</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TMHO5N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008436</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UGJLDO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008437</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WHDGS9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008428</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WS21ML</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008434</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YTZX8N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008459</td></tr></tbody></table>

</details>

---

## Defect 5: Card Label is not a listed code of four characters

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-008491**<br>**Test case IDs:** TC-008491, TC-008525, TC-008557, TC-008589, TC-008611, TC-008614, TC-008617, TC-008620<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-008491** (BR23_TS5_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008525 (BR23_TS6_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008557 (BR23_TS7_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008589 (BR23_TS8_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008611 (BR23_TS13_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008614 (BR23_TS14_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008617 (BR23_TS15_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008620 (BR23_TS16_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-008491** (BR23_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008491.step1.auth-only.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008491.step1.auth-only.json>))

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
      "AccountNumber": "381191140677999763391740",
      "CardDiscretionaryBlockData": "494277144061549612389828507322674884334362504367228",
      "EncryptedPINBlockData": "E6603D872F1B1B0B7C0025002897E589FF4A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084911",
      "ApprovalNumber": "P35QFS",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-008491.step2.completion.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008491.step2.completion.json>))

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
      "AccountNumber": "381191140677999763391740",
      "CardDiscretionaryBlockData": "494277144061549612389828507322674884334362504367228",
      "EncryptedPINBlockData": "220F46F03FD2C8D7F39AF6EB84B320D853BF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084911",
      "ApprovalNumber": "63X57U",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-008491.step3.totals.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008491.step3.totals.json>))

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
      "HardwareVersion": "E50331TT",
      "SoftwareVersion": "21YGQLC7",
      "FirmwareVersion": "N647P8Y3",
      "SequenceNumber": "084912",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "6868",  // ❌ ACTUAL "6868" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `6868` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '6868' is not a Card Label code<br><br>**Check by hand:** [TD-TC-008491.step3.totals.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008491.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0137</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008620 (step 2)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1060</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008617 (step 2)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1285</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008557 (step 3)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4422</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008589 (step 3)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6334</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008611 (step 2)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6868</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008491 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>7001</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008525 (step 3)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>7911</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008614 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-008498**<br>**Test case IDs:** TC-008498, TC-008532, TC-008564, TC-008596<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-008498** (BR23_TS5_TC26) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008532 (BR23_TS6_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008564 (BR23_TS7_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008596 (BR23_TS8_TC26) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-008498** (BR23_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008498.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008498.json>))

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
      "AccountNumber": "751500680711590225947756",
      "CardDiscretionaryBlockData": "613206979855518212796688746710740857396009448694469",
      "EncryptedPINBlockData": "C5C07E160DECBC0BBA5CAAB6F949EE1BDB72",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084981",
      "ApprovalNumber": "CAIERB",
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
          "VariableInformation": "5307"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-008498.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008498.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-008498, TC-008532, TC-008564, TC-008596</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-008579**<br>**Test case IDs:** TC-008579<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-008579** (BR23_TS8_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-008579** (BR23_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008579.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008579.json>))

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
        "TransactionType": "3",
        "CardType": "079"
      },
      "AccountNumber": "642100172460556452457080",
      "CardDiscretionaryBlockData": "606450790257421838541955218953112342312063926909675",
      "EncryptedPINBlockData": "5811EC623E0E7D26507CD41F62FE8DD7FE88",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "085791",
      "ApprovalNumber": "634AZQ",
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
      "TokenPANSuffix": "4717",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-008579.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008579.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-008579</td></tr></tbody></table>

</details>

---

## Defect 8: Transaction type not supported for stored value card processing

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-008499**<br>**Test case IDs:** TC-008499..TC-008501<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-008499** (BR23_TS5_TC27) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008500 (BR23_TS5_TC28) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008501 (BR23_TS5_TC29) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-014` · High

</td>
<td align="left" valign="top">

**Test cases for stored value card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for stored value card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Stored value test cases use Mail/Phone (6/B) and Account Verification (A, listed only for InComm), which 10.7.3 (p.128) does not list.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following point-of-sale transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following customer-activated transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
<td align="left" valign="top">

**Worked example - TC-008499** (BR23_TS5_TC27) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for stored value card processing  [D-PRG-014]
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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-008499.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008499.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "015971340521238063291864",
      "CardDiscretionaryBlockData": "409153186893265695770839146325522048983907431245809",
      "EncryptedPINBlockData": "D839A3C52B53B92816183B3374EDDEC4DE3F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084991",
      "ApprovalNumber": "CAIERB",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for stored value card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/netspend_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.128](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-014 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-008499</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-008501</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-008500</td></tr></tbody></table>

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

**189 test cases · 214 test data files** (155 positive / 34 negative)<br>**DEV status of these test cases:** `pending_sme` 189 · `needs_client_input` 130 · `requires_review` 189<br>**Example:** **TC-008465**<br>**Test case IDs:** TC-008422, TC-008427, TC-008433, TC-008438, TC-008445, TC-008450, TC-008456, TC-008461, TC-008465, TC-008467..TC-008469, TC-008471..TC-008472, TC-008476..TC-008492, TC-008494, TC-008496, TC-008498..TC-008502, TC-008504..TC-008506, TC-008508..TC-008509, TC-008513..TC-008526, TC-008528..TC-008530, TC-008532..TC-008533, TC-008535..TC-008537, TC-008539..TC-008540, TC-008544..TC-008558, TC-008560..TC-008562, TC-008564..TC-008565, TC-008567..TC-008569, TC-008571..TC-008572, TC-008576..TC-008590, TC-008592..TC-008594, TC-008596..TC-008598, TC-008600..TC-008611, TC-008613..TC-008623, TC-008625..TC-008635, TC-008637..TC-008647, TC-008649..TC-008659, TC-008661..TC-008671, TC-008673..TC-008681<br>

<details><summary>All 189 test cases (ID - name)</summary>

• TC-008422 (BR23_TS1_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008427 (BR23_TS1_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008433 (BR23_TS2_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008438 (BR23_TS2_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008445 (BR23_TS3_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008450 (BR23_TS3_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008456 (BR23_TS4_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008461 (BR23_TS4_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-008465** (BR23_TS5_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008467 (BR23_TS5_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-008468 (BR23_TS5_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-008469 (BR23_TS5_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-008471 (BR23_TS5_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008472 (BR23_TS5_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-008476 (BR23_TS5_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-008477 (BR23_TS5_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-008478 (BR23_TS5_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-008479 (BR23_TS5_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-008480 (BR23_TS5_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-008481 (BR23_TS5_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-008482 (BR23_TS5_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-008483 (BR23_TS5_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-008484 (BR23_TS5_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008485 (BR23_TS5_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008486 (BR23_TS5_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-008487 (BR23_TS5_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-008488 (BR23_TS5_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-008489 (BR23_TS5_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-008490 (BR23_TS5_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008491 (BR23_TS5_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008492 (BR23_TS5_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008494 (BR23_TS5_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-008496 (BR23_TS5_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008498 (BR23_TS5_TC26) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008499 (BR23_TS5_TC27) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008500 (BR23_TS5_TC28) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008501 (BR23_TS5_TC29) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-008502 (BR23_TS6_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008504 (BR23_TS6_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008505 (BR23_TS6_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008506 (BR23_TS6_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008508 (BR23_TS6_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008509 (BR23_TS6_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008513 (BR23_TS6_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008514 (BR23_TS6_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008515 (BR23_TS6_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008516 (BR23_TS6_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008517 (BR23_TS6_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008518 (BR23_TS6_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008519 (BR23_TS6_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008520 (BR23_TS6_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008521 (BR23_TS6_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008522 (BR23_TS6_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008523 (BR23_TS6_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008524 (BR23_TS6_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008525 (BR23_TS6_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008526 (BR23_TS6_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008528 (BR23_TS6_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008529 (BR23_TS6_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008530 (BR23_TS6_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008532 (BR23_TS6_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008533 (BR23_TS7_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008535 (BR23_TS7_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008536 (BR23_TS7_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008537 (BR23_TS7_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008539 (BR23_TS7_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008540 (BR23_TS7_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008544 (BR23_TS7_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008545 (BR23_TS7_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008546 (BR23_TS7_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008547 (BR23_TS7_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-008548 (BR23_TS7_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008549 (BR23_TS7_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008550 (BR23_TS7_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008551 (BR23_TS7_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008552 (BR23_TS7_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008553 (BR23_TS7_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008554 (BR23_TS7_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008555 (BR23_TS7_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008556 (BR23_TS7_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008557 (BR23_TS7_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008558 (BR23_TS7_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008560 (BR23_TS7_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008561 (BR23_TS7_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008562 (BR23_TS7_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008564 (BR23_TS7_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008565 (BR23_TS8_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008567 (BR23_TS8_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008568 (BR23_TS8_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008569 (BR23_TS8_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008571 (BR23_TS8_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008572 (BR23_TS8_TC7) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008576 (BR23_TS8_TC8) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008577 (BR23_TS8_TC9) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008578 (BR23_TS8_TC10) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008579 (BR23_TS8_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-008580 (BR23_TS8_TC12) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008581 (BR23_TS8_TC13) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008582 (BR23_TS8_TC14) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008583 (BR23_TS8_TC15) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008584 (BR23_TS8_TC16) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008585 (BR23_TS8_TC17) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008586 (BR23_TS8_TC18) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008587 (BR23_TS8_TC19) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008588 (BR23_TS8_TC20) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008589 (BR23_TS8_TC21) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008590 (BR23_TS8_TC22) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008592 (BR23_TS8_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008593 (BR23_TS8_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008594 (BR23_TS8_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008596 (BR23_TS8_TC26) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008597 (BR23_TS9_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-008598 (BR23_TS9_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008600 (BR23_TS9_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-008601 (BR23_TS10_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008602 (BR23_TS10_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008603 (BR23_TS10_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008604 (BR23_TS11_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008605 (BR23_TS11_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008606 (BR23_TS11_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008607 (BR23_TS12_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008608 (BR23_TS12_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008609 (BR23_TS12_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008610 (BR23_TS13_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-008611 (BR23_TS13_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008613 (BR23_TS14_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-008614 (BR23_TS14_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008615 (BR23_TS14_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008616 (BR23_TS15_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-008617 (BR23_TS15_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008618 (BR23_TS15_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008619 (BR23_TS16_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-008620 (BR23_TS16_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008621 (BR23_TS16_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008622 (BR23_TS17_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-008623 (BR23_TS17_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008625 (BR23_TS18_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-008626 (BR23_TS18_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008627 (BR23_TS18_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008628 (BR23_TS19_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-008629 (BR23_TS19_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008630 (BR23_TS19_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008631 (BR23_TS20_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-008632 (BR23_TS20_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008633 (BR23_TS20_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008634 (BR23_TS21_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-008635 (BR23_TS21_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008637 (BR23_TS22_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-008638 (BR23_TS22_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008639 (BR23_TS22_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008640 (BR23_TS23_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-008641 (BR23_TS23_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008642 (BR23_TS23_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008643 (BR23_TS24_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-008644 (BR23_TS24_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008645 (BR23_TS24_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008646 (BR23_TS25_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-008647 (BR23_TS25_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008649 (BR23_TS26_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-008650 (BR23_TS26_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008651 (BR23_TS26_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008652 (BR23_TS27_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-008653 (BR23_TS27_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008654 (BR23_TS27_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008655 (BR23_TS28_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-008656 (BR23_TS28_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008657 (BR23_TS28_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008658 (BR23_TS29_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-008659 (BR23_TS29_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008661 (BR23_TS30_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-008662 (BR23_TS30_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008663 (BR23_TS30_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008664 (BR23_TS31_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-008665 (BR23_TS31_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008666 (BR23_TS31_TC4) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008667 (BR23_TS32_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-008668 (BR23_TS32_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008669 (BR23_TS32_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008670 (BR23_TS33_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-008671 (BR23_TS33_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008673 (BR23_TS34_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-008674 (BR23_TS34_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008675 (BR23_TS34_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008676 (BR23_TS35_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-008677 (BR23_TS35_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008678 (BR23_TS35_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008679 (BR23_TS36_TC1) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-008680 (BR23_TS36_TC2) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008681 (BR23_TS36_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-008465** (BR23_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008465.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008465.json>))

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
      "AccountNumber": "751500680711590225947756",
      "CardDiscretionaryBlockData": "613206979855518212796688746710740857396009448694469",
      "EncryptedPINBlockData": "C5C07E160DECBC0BBA5CAAB6F949EE1BDB72",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084651",
      "ApprovalNumber": "CAIERB",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-008465.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008465.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 214 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>214</td><td>TC-008422 (step 2), TC-008427 (step 2), TC-008433 (step 2), TC-008438 (step 2), TC-008445 (step 2), TC-008450 (step 2), TC-008456 (step 2), TC-008461 (step 2), TC-008465, TC-008467, TC-008468, TC-008469, TC-008471, TC-008472, TC-008476, TC-008477, TC-008478, TC-008479, TC-008480, TC-008481, TC-008482, TC-008482 (step 2), TC-008483, TC-008484, TC-008484 (step 3), TC-008485, TC-008486, TC-008487, TC-008488, TC-008488 (step 2), TC-008489, TC-008489 (step 2), TC-008489 (step 3), TC-008490, TC-008490 (step 2), TC-008491, TC-008492, TC-008494, TC-008496, TC-008498, TC-008499, TC-008500, TC-008501, TC-008502, TC-008504, TC-008505, TC-008506, TC-008508, TC-008509, TC-008513, TC-008514, TC-008515, TC-008516, TC-008516 (step 2), TC-008517, TC-008518, TC-008518 (step 3), TC-008519, TC-008520, TC-008521, TC-008522, TC-008522 (step 2), TC-008523, TC-008523 (step 2), TC-008523 (step 3), TC-008524, TC-008524 (step 2), TC-008525, TC-008526, TC-008528, TC-008529, TC-008530, TC-008532, TC-008533, TC-008535, TC-008536, TC-008537, TC-008539, TC-008540, TC-008544, TC-008545, TC-008546, TC-008547, TC-008548, TC-008548 (step 2), TC-008549, TC-008550, TC-008550 (step 3), TC-008551, TC-008552, TC-008553, TC-008554, TC-008554 (step 2), TC-008555, TC-008555 (step 2), TC-008555 (step 3), TC-008556, TC-008556 (step 2), TC-008557, TC-008558, TC-008560, TC-008561, TC-008562, TC-008564, TC-008565, TC-008567, TC-008568, TC-008569, TC-008571, TC-008572, TC-008576, TC-008577, TC-008578, TC-008579, TC-008580, TC-008580 (step 2), TC-008581, TC-008582, TC-008582 (step 3), TC-008583, TC-008584, TC-008585, TC-008586, TC-008586 (step 2), TC-008587, TC-008587 (step 2), TC-008587 (step 3), TC-008588, TC-008588 (step 2), TC-008589, TC-008590, TC-008592, TC-008593, TC-008594, TC-008596, TC-008597, TC-008598, TC-008600, TC-008600 (step 2), TC-008601, TC-008602, TC-008603, TC-008604, TC-008605, TC-008606, TC-008607, TC-008608, TC-008609, TC-008610, TC-008611, TC-008613, TC-008614, TC-008615, TC-008616, TC-008617, TC-008618, TC-008619, TC-008620, TC-008621, TC-008622, TC-008623, TC-008625, TC-008626, TC-008627, TC-008628, TC-008629, TC-008630, TC-008631, TC-008632, TC-008633, TC-008634, TC-008635, TC-008637, TC-008638, TC-008639, TC-008640, TC-008641, TC-008642, TC-008643, TC-008644, TC-008645, TC-008646, TC-008647, TC-008649, TC-008650, TC-008651, TC-008652, TC-008653, TC-008654, TC-008655, TC-008656, TC-008657, TC-008658, TC-008659, TC-008661, TC-008662, TC-008663, TC-008664, TC-008665, TC-008666, TC-008667, TC-008668, TC-008669, TC-008670, TC-008671, TC-008673, TC-008674, TC-008675, TC-008676, TC-008677, TC-008678, TC-008679, TC-008680, TC-008681</td></tr></tbody></table>

</details>

---

## Defect 10: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-008496**<br>**Test case IDs:** TC-008496, TC-008530, TC-008562, TC-008594<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-008496** (BR23_TS5_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008530 (BR23_TS6_TC23) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008562 (BR23_TS7_TC24) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008594 (BR23_TS8_TC25) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-008496** (BR23_TS5_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008496.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008496.json>))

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
      "AccountNumber": "751500680711590225947756",
      "CardDiscretionaryBlockData": "613206979855518212796688746710740857396009448694469",
      "EncryptedPINBlockData": "C5C07E160DECBC0BBA5CAAB6F949EE1BDB72",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084961",
      "ApprovalNumber": "CAIERB",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-008496.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008496.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-008496, TC-008530, TC-008562, TC-008594</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-008471**<br>**Test case IDs:** TC-008471, TC-008539, TC-008571<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-008471** (BR23_TS5_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008539 (BR23_TS7_TC5) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008571 (BR23_TS8_TC6) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-008471** (BR23_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008471.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008471.json>))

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
      "AccountNumber": "751500680711590225947756",
      "CardDiscretionaryBlockData": "613206979855518212796688746710740857396009448694469",
      "EncryptedPINBlockData": "C5C07E160DECBC0BBA5CAAB6F949EE1BDB72",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "084711",
      "ApprovalNumber": "CAIERB",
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
          "VariableInformation": "28593950"  // ❌ ACTUAL "28593950" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `28593950` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '28593950' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-008471.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008471.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>07598654</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-008571</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>28593950</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-008471</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>66346317</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-008539</td></tr></tbody></table>

</details>

---

## Defect 12: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-008579**<br>**Test case IDs:** TC-008579<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-008579** (BR23_TS8_TC11) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-008579** (BR23_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008579.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008579.json>))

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
        "TransactionType": "3",
        "CardType": "079"
      },
      "AccountNumber": "642100172460556452457080",
      "CardDiscretionaryBlockData": "606450790257421838541955218953112342312063926909675",
      "EncryptedPINBlockData": "5811EC623E0E7D26507CD41F62FE8DD7FE88",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "085791",
      "ApprovalNumber": "634AZQ",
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
      "TokenPANSuffix": "4717",  // ❌ ACTUAL "4717" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `4717` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-008579.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008579.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>4717</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-008579</td></tr></tbody></table>

</details>

---

## Defect 13: Step message label does not match the transaction actually sent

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-008600**<br>**Test case IDs:** TC-008600<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-008600** (BR23_TS9_TC3) - BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-008600** (BR23_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-008600.step1.return.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008600.step1.return.json>))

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
      "AccountNumber": "081142208754798251311340",
      "CardDiscretionaryBlockData": "401121152505457970652722571100787684092031311671151",
      "EncryptedPINBlockData": "D6B6C52EE4B38D22DC2E130D333A3C90FF7E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "086001",
      "ApprovalNumber": "GOY7C0",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-008600.step2.void-return.json](<../../../Full-run-11_Dec/netspend_stored_value/test_data/TD-TC-008600.step2.void-return.json>))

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
      "AccountNumber": "081142208754798251311340",
      "CardDiscretionaryBlockData": "401121152505457970652722571100787684092031311671151",
      "EncryptedPINBlockData": "95D551366A2DC65C6135B8277EC5CACE172E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "086001",
      "ApprovalNumber": "85QR8V",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/netspend_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-008600 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011627Z` · 2026-12-13 01:16 UTC
