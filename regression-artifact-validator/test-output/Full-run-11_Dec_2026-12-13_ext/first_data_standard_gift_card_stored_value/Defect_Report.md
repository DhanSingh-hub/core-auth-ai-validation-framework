# Full-run-11_Dec - first_data_standard_gift_card_stored_value (BR61 BUYPASS ATL105 First Data Standard Gift Card Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/first_data_standard_gift_card_stored_value](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value>) - BR `first_data_standard_gift_card_stored_value` (BR61 BUYPASS ATL105 First Data Standard Gift Card Stored Value, build `full-atl105-8f6118cc3c`), validated only from this run's own files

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
<tr><td>10</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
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

**224 test cases · 321 test data files** (187 positive / 37 negative)<br>**DEV status of these test cases:** `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224<br>**Example:** **TC-017420**<br>**Test case IDs:** TC-017420..TC-017429, TC-017431..TC-017440, TC-017442..TC-017465, TC-017467..TC-017469, TC-017471..TC-017472, TC-017476..TC-017492, TC-017494, TC-017496, TC-017498..TC-017502, TC-017504..TC-017506, TC-017508..TC-017509, TC-017513..TC-017526, TC-017528..TC-017530, TC-017532..TC-017533, TC-017535..TC-017537, TC-017539..TC-017540, TC-017544..TC-017558, TC-017560..TC-017562, TC-017564..TC-017565, TC-017567..TC-017569, TC-017571..TC-017572, TC-017576..TC-017590, TC-017592..TC-017594, TC-017596..TC-017598, TC-017600..TC-017611, TC-017613..TC-017623, TC-017625..TC-017635, TC-017637..TC-017647, TC-017649..TC-017659, TC-017661..TC-017671, TC-017673..TC-017681<br>

<details><summary>All 224 test cases (ID - name)</summary>

• **TC-017420** (BR61_TS1_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-017421 (BR61_TS1_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-017422 (BR61_TS1_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-017423 (BR61_TS1_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-017424 (BR61_TS1_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-017425 (BR61_TS1_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-017426 (BR61_TS1_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-017427 (BR61_TS1_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017428 (BR61_TS1_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017429 (BR61_TS1_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017431 (BR61_TS2_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017432 (BR61_TS2_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017433 (BR61_TS2_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017434 (BR61_TS2_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017435 (BR61_TS2_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017436 (BR61_TS2_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017437 (BR61_TS2_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017438 (BR61_TS2_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017439 (BR61_TS2_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017440 (BR61_TS2_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017442 (BR61_TS2_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017443 (BR61_TS3_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017444 (BR61_TS3_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017445 (BR61_TS3_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017446 (BR61_TS3_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017447 (BR61_TS3_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017448 (BR61_TS3_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017449 (BR61_TS3_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017450 (BR61_TS3_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017451 (BR61_TS3_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017452 (BR61_TS3_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017453 (BR61_TS3_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017454 (BR61_TS4_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017455 (BR61_TS4_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017456 (BR61_TS4_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017457 (BR61_TS4_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017458 (BR61_TS4_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017459 (BR61_TS4_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017460 (BR61_TS4_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017461 (BR61_TS4_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017462 (BR61_TS4_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017463 (BR61_TS4_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017464 (BR61_TS4_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017465 (BR61_TS5_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-017467 (BR61_TS5_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-017468 (BR61_TS5_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-017469 (BR61_TS5_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-017471 (BR61_TS5_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-017472 (BR61_TS5_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-017476 (BR61_TS5_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-017477 (BR61_TS5_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-017478 (BR61_TS5_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-017479 (BR61_TS5_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-017480 (BR61_TS5_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-017481 (BR61_TS5_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-017482 (BR61_TS5_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-017483 (BR61_TS5_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-017484 (BR61_TS5_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-017485 (BR61_TS5_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-017486 (BR61_TS5_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-017487 (BR61_TS5_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-017488 (BR61_TS5_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-017489 (BR61_TS5_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-017490 (BR61_TS5_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-017491 (BR61_TS5_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017492 (BR61_TS5_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-017494 (BR61_TS5_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-017496 (BR61_TS5_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-017498 (BR61_TS5_TC26) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-017499 (BR61_TS5_TC27) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017500 (BR61_TS5_TC28) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017501 (BR61_TS5_TC29) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-017502 (BR61_TS6_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-017504 (BR61_TS6_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-017505 (BR61_TS6_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017506 (BR61_TS6_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-017508 (BR61_TS6_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017509 (BR61_TS6_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-017513 (BR61_TS6_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-017514 (BR61_TS6_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-017515 (BR61_TS6_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-017516 (BR61_TS6_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-017517 (BR61_TS6_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-017518 (BR61_TS6_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017519 (BR61_TS6_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017520 (BR61_TS6_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-017521 (BR61_TS6_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-017522 (BR61_TS6_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-017523 (BR61_TS6_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-017524 (BR61_TS6_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017525 (BR61_TS6_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017526 (BR61_TS6_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017528 (BR61_TS6_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-017529 (BR61_TS6_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017530 (BR61_TS6_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017532 (BR61_TS6_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017533 (BR61_TS7_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-017535 (BR61_TS7_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-017536 (BR61_TS7_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017537 (BR61_TS7_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-017539 (BR61_TS7_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017540 (BR61_TS7_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-017544 (BR61_TS7_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-017545 (BR61_TS7_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-017546 (BR61_TS7_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-017547 (BR61_TS7_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-017548 (BR61_TS7_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-017549 (BR61_TS7_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-017550 (BR61_TS7_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017551 (BR61_TS7_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017552 (BR61_TS7_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-017553 (BR61_TS7_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-017554 (BR61_TS7_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-017555 (BR61_TS7_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-017556 (BR61_TS7_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017557 (BR61_TS7_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017558 (BR61_TS7_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017560 (BR61_TS7_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-017561 (BR61_TS7_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017562 (BR61_TS7_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017564 (BR61_TS7_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017565 (BR61_TS8_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-017567 (BR61_TS8_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-017568 (BR61_TS8_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017569 (BR61_TS8_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-017571 (BR61_TS8_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017572 (BR61_TS8_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-017576 (BR61_TS8_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-017577 (BR61_TS8_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-017578 (BR61_TS8_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-017579 (BR61_TS8_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-017580 (BR61_TS8_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-017581 (BR61_TS8_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-017582 (BR61_TS8_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017583 (BR61_TS8_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017584 (BR61_TS8_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-017585 (BR61_TS8_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-017586 (BR61_TS8_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-017587 (BR61_TS8_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-017588 (BR61_TS8_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017589 (BR61_TS8_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017590 (BR61_TS8_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017592 (BR61_TS8_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-017593 (BR61_TS8_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017594 (BR61_TS8_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017596 (BR61_TS8_TC26) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017597 (BR61_TS9_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-017598 (BR61_TS9_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017600 (BR61_TS9_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-017601 (BR61_TS10_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017602 (BR61_TS10_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017603 (BR61_TS10_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017604 (BR61_TS11_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017605 (BR61_TS11_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017606 (BR61_TS11_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017607 (BR61_TS12_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017608 (BR61_TS12_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017609 (BR61_TS12_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017610 (BR61_TS13_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-017611 (BR61_TS13_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017613 (BR61_TS14_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-017614 (BR61_TS14_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017615 (BR61_TS14_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017616 (BR61_TS15_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-017617 (BR61_TS15_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017618 (BR61_TS15_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017619 (BR61_TS16_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-017620 (BR61_TS16_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017621 (BR61_TS16_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017622 (BR61_TS17_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-017623 (BR61_TS17_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-017625 (BR61_TS18_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-017626 (BR61_TS18_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017627 (BR61_TS18_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017628 (BR61_TS19_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-017629 (BR61_TS19_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017630 (BR61_TS19_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017631 (BR61_TS20_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-017632 (BR61_TS20_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017633 (BR61_TS20_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017634 (BR61_TS21_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-017635 (BR61_TS21_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-017637 (BR61_TS22_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-017638 (BR61_TS22_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017639 (BR61_TS22_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017640 (BR61_TS23_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-017641 (BR61_TS23_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017642 (BR61_TS23_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017643 (BR61_TS24_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-017644 (BR61_TS24_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017645 (BR61_TS24_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017646 (BR61_TS25_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-017647 (BR61_TS25_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-017649 (BR61_TS26_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-017650 (BR61_TS26_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017651 (BR61_TS26_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-017652 (BR61_TS27_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-017653 (BR61_TS27_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017654 (BR61_TS27_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-017655 (BR61_TS28_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-017656 (BR61_TS28_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017657 (BR61_TS28_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-017658 (BR61_TS29_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-017659 (BR61_TS29_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017661 (BR61_TS30_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-017662 (BR61_TS30_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017663 (BR61_TS30_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-017664 (BR61_TS31_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-017665 (BR61_TS31_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017666 (BR61_TS31_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-017667 (BR61_TS32_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-017668 (BR61_TS32_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017669 (BR61_TS32_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-017670 (BR61_TS33_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-017671 (BR61_TS33_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017673 (BR61_TS34_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-017674 (BR61_TS34_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017675 (BR61_TS34_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017676 (BR61_TS35_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-017677 (BR61_TS35_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017678 (BR61_TS35_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017679 (BR61_TS36_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-017680 (BR61_TS36_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017681 (BR61_TS36_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-017420** (BR61_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017420.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017420.json>))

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
      "AccountNumber": "783811702986498433777039",
      "CardDiscretionaryBlockData": "214803378436274364711544064112832487476348676120109",
      "EncryptedPINBlockData": "BCDC883E922987F650A82A3B3E227B5E02C9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174201",
      "ApprovalNumber": "Z8HZ7V",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-017420.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017420.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 321 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-017554 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>9</td><td>TC-017616, TC-017617, TC-017618, TC-017652, TC-017653, TC-017654, TC-017664, TC-017665, TC-017666</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-017443, TC-017444, TC-017445, TC-017445 (step 2), TC-017446, TC-017446 (step 2), TC-017447, TC-017447 (step 2), TC-017447 (step 3), TC-017448, TC-017448 (step 2), TC-017449, TC-017449 (step 2), TC-017449 (step 3), TC-017449 (step 4), TC-017450, TC-017450 (step 2), TC-017451, TC-017451 (step 2), TC-017452, TC-017453, TC-017533, TC-017535, TC-017536, TC-017537, TC-017539, TC-017540, TC-017544, TC-017545, TC-017546, TC-017547, TC-017548, TC-017548 (step 2), TC-017549, TC-017549 (step 2), TC-017550, TC-017550 (step 2), TC-017550 (step 3), TC-017551, TC-017551 (step 2), TC-017551 (step 3), TC-017552, TC-017552 (step 2), TC-017553, TC-017553 (step 2), TC-017554, TC-017555, TC-017555 (step 2), TC-017555 (step 3), TC-017556, TC-017556 (step 2), TC-017557, TC-017557 (step 2), TC-017558, TC-017560, TC-017560 (step 2), TC-017561, TC-017562, TC-017564, TC-017604, TC-017605, TC-017606, TC-017628, TC-017629, TC-017630, TC-017640, TC-017641, TC-017642, TC-017676, TC-017677, TC-017678</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-017488 (step 2), TC-017522 (step 2), TC-017586 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>24</td><td>TC-017610, TC-017611, TC-017613, TC-017614, TC-017615, TC-017619, TC-017620, TC-017621, TC-017646, TC-017647, TC-017649, TC-017650, TC-017651, TC-017655, TC-017656, TC-017657, TC-017658, TC-017659, TC-017661, TC-017662, TC-017663, TC-017667, TC-017668, TC-017669</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>213</td><td>TC-017420, TC-017421, TC-017422, TC-017422 (step 2), TC-017423, TC-017423 (step 2), TC-017424, TC-017424 (step 2), TC-017424 (step 3), TC-017425, TC-017425 (step 2), TC-017426, TC-017426 (step 2), TC-017426 (step 3), TC-017426 (step 4), TC-017427, TC-017427 (step 2), TC-017428, TC-017428 (step 2), TC-017429, TC-017431, TC-017432, TC-017433, TC-017433 (step 2), TC-017434, TC-017434 (step 2), TC-017435, TC-017435 (step 2), TC-017435 (step 3), TC-017436, TC-017436 (step 2), TC-017437, TC-017437 (step 2), TC-017437 (step 3), TC-017437 (step 4), TC-017438, TC-017438 (step 2), TC-017439, TC-017439 (step 2), TC-017440, TC-017442, TC-017454, TC-017455, TC-017456, TC-017456 (step 2), TC-017457, TC-017457 (step 2), TC-017458, TC-017458 (step 2), TC-017458 (step 3), TC-017459, TC-017459 (step 2), TC-017460, TC-017460 (step 2), TC-017460 (step 3), TC-017460 (step 4), TC-017461, TC-017461 (step 2), TC-017462, TC-017462 (step 2), TC-017463, TC-017464, TC-017465, TC-017467, TC-017468, TC-017469, TC-017471, TC-017472, TC-017476, TC-017477, TC-017478, TC-017479, TC-017480, TC-017481, TC-017482, TC-017482 (step 2), TC-017483, TC-017483 (step 2), TC-017484, TC-017484 (step 2), TC-017484 (step 3), TC-017485, TC-017485 (step 2), TC-017485 (step 3), TC-017486, TC-017486 (step 2), TC-017487, TC-017487 (step 2), TC-017488, TC-017489, TC-017489 (step 2), TC-017489 (step 3), TC-017490, TC-017490 (step 2), TC-017491, TC-017491 (step 2), TC-017492, TC-017494, TC-017494 (step 2), TC-017496, TC-017498, TC-017499, TC-017500, TC-017501, TC-017502, TC-017504, TC-017505, TC-017506, TC-017508, TC-017509, TC-017513, TC-017514, TC-017515, TC-017516, TC-017516 (step 2), TC-017517, TC-017517 (step 2), TC-017518, TC-017518 (step 2), TC-017518 (step 3), TC-017519, TC-017519 (step 2), TC-017519 (step 3), TC-017520, TC-017520 (step 2), TC-017521, TC-017521 (step 2), TC-017522, TC-017523, TC-017523 (step 2), TC-017523 (step 3), TC-017524, TC-017524 (step 2), TC-017525, TC-017525 (step 2), TC-017526, TC-017528, TC-017528 (step 2), TC-017529, TC-017530, TC-017532, TC-017565, TC-017567, TC-017568, TC-017569, TC-017571, TC-017572, TC-017576, TC-017577, TC-017578, TC-017579, TC-017580, TC-017580 (step 2), TC-017581, TC-017581 (step 2), TC-017582, TC-017582 (step 2), TC-017582 (step 3), TC-017583, TC-017583 (step 2), TC-017583 (step 3), TC-017584, TC-017584 (step 2), TC-017585, TC-017585 (step 2), TC-017586, TC-017587, TC-017587 (step 2), TC-017587 (step 3), TC-017588, TC-017588 (step 2), TC-017589, TC-017589 (step 2), TC-017590, TC-017592, TC-017592 (step 2), TC-017593, TC-017594, TC-017596, TC-017597, TC-017598, TC-017600, TC-017600 (step 2), TC-017601, TC-017602, TC-017603, TC-017607, TC-017608, TC-017609, TC-017622, TC-017623, TC-017625, TC-017626, TC-017627, TC-017631, TC-017632, TC-017633, TC-017634, TC-017635, TC-017637, TC-017638, TC-017639, TC-017643, TC-017644, TC-017645, TC-017670, TC-017671, TC-017673, TC-017674, TC-017675, TC-017679, TC-017680, TC-017681</td></tr></tbody></table>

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

**112 test cases · 161 test data files** (95 positive / 17 negative)<br>**DEV status of these test cases:** `pending_sme` 112 · `needs_client_input` 59 · `requires_review` 110<br>**Example:** **TC-017431**<br>**Test case IDs:** TC-017420..TC-017429, TC-017431..TC-017440, TC-017442, TC-017465, TC-017467..TC-017469, TC-017471..TC-017472, TC-017476..TC-017492, TC-017494, TC-017496, TC-017498..TC-017502, TC-017504..TC-017506, TC-017508..TC-017509, TC-017513..TC-017526, TC-017528..TC-017530, TC-017532, TC-017597..TC-017598, TC-017600..TC-017603, TC-017610..TC-017611, TC-017613..TC-017615, TC-017622..TC-017623, TC-017625..TC-017627, TC-017634..TC-017635, TC-017637..TC-017639, TC-017646..TC-017647, TC-017649..TC-017651, TC-017658..TC-017659, TC-017661..TC-017663, TC-017670..TC-017671, TC-017673..TC-017675, TC-017684..TC-017685<br>

<details><summary>All 112 test cases (ID - name)</summary>

• TC-017420 (BR61_TS1_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-017421 (BR61_TS1_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-017422 (BR61_TS1_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-017423 (BR61_TS1_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-017424 (BR61_TS1_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-017425 (BR61_TS1_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-017426 (BR61_TS1_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-017427 (BR61_TS1_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017428 (BR61_TS1_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017429 (BR61_TS1_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• **TC-017431** (BR61_TS2_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017432 (BR61_TS2_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017433 (BR61_TS2_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017434 (BR61_TS2_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017435 (BR61_TS2_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017436 (BR61_TS2_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017437 (BR61_TS2_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017438 (BR61_TS2_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017439 (BR61_TS2_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017440 (BR61_TS2_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017442 (BR61_TS2_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017465 (BR61_TS5_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-017467 (BR61_TS5_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-017468 (BR61_TS5_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-017469 (BR61_TS5_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-017471 (BR61_TS5_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-017472 (BR61_TS5_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-017476 (BR61_TS5_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-017477 (BR61_TS5_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-017478 (BR61_TS5_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-017479 (BR61_TS5_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-017480 (BR61_TS5_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-017481 (BR61_TS5_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-017482 (BR61_TS5_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-017483 (BR61_TS5_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-017484 (BR61_TS5_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-017485 (BR61_TS5_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-017486 (BR61_TS5_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-017487 (BR61_TS5_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-017488 (BR61_TS5_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-017489 (BR61_TS5_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-017490 (BR61_TS5_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-017491 (BR61_TS5_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017492 (BR61_TS5_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-017494 (BR61_TS5_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-017496 (BR61_TS5_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-017498 (BR61_TS5_TC26) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-017499 (BR61_TS5_TC27) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017500 (BR61_TS5_TC28) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017501 (BR61_TS5_TC29) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-017502 (BR61_TS6_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-017504 (BR61_TS6_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-017505 (BR61_TS6_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017506 (BR61_TS6_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-017508 (BR61_TS6_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017509 (BR61_TS6_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-017513 (BR61_TS6_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-017514 (BR61_TS6_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-017515 (BR61_TS6_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-017516 (BR61_TS6_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-017517 (BR61_TS6_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-017518 (BR61_TS6_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017519 (BR61_TS6_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017520 (BR61_TS6_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-017521 (BR61_TS6_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-017522 (BR61_TS6_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-017523 (BR61_TS6_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-017524 (BR61_TS6_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017525 (BR61_TS6_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017526 (BR61_TS6_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017528 (BR61_TS6_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-017529 (BR61_TS6_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017530 (BR61_TS6_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017532 (BR61_TS6_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017597 (BR61_TS9_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-017598 (BR61_TS9_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017600 (BR61_TS9_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-017601 (BR61_TS10_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017602 (BR61_TS10_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017603 (BR61_TS10_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017610 (BR61_TS13_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-017611 (BR61_TS13_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017613 (BR61_TS14_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-017614 (BR61_TS14_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017615 (BR61_TS14_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017622 (BR61_TS17_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-017623 (BR61_TS17_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-017625 (BR61_TS18_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-017626 (BR61_TS18_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017627 (BR61_TS18_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017634 (BR61_TS21_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-017635 (BR61_TS21_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-017637 (BR61_TS22_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-017638 (BR61_TS22_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017639 (BR61_TS22_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017646 (BR61_TS25_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-017647 (BR61_TS25_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-017649 (BR61_TS26_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-017650 (BR61_TS26_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017651 (BR61_TS26_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-017658 (BR61_TS29_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-017659 (BR61_TS29_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017661 (BR61_TS30_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-017662 (BR61_TS30_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017663 (BR61_TS30_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-017670 (BR61_TS33_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-017671 (BR61_TS33_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017673 (BR61_TS34_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-017674 (BR61_TS34_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017675 (BR61_TS34_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017684 (BR61_TS29_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card Required field Terminal Identifier omitted → declined<br>• TC-017685 (BR61_TS33_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-017431** (BR61_TS2_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017431.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017431.json>))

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
      "AccountNumber": "168046513802827734696878",
      "CardDiscretionaryBlockData": "884334832197145792107778805935554364909051784446054",  // ❌ ACTUAL "884334832197145792107778805935554364909051784446054" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "5BF87954111563CF9B5C2DF76A02242BEE33",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174311",
      "ApprovalNumber": "CKF0PS",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `884334832197145792107778805935554364909051784446054` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-017431.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017431.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 161 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>023672326276492331873540851365907699947308211777016</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017523, TC-017523 (step 2), TC-017523 (step 3)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>040667112321574452382836124833737252229736292224031</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017623</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>042432932833033361087510213064413330634336614132746</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017601, TC-017603</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>048913821290405965803270668052865007109164252932061</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017492</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>049405524772195039579558080687239498386161030754131</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017674</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>061608089821671003958154115609588419643345382138482</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017485, TC-017485 (step 2), TC-017485 (step 3)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>070720498088285261705701415872650725269656862396638</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017519, TC-017519 (step 2), TC-017519 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>100758132308876628671649853066767760536637429794557</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017489, TC-017489 (step 2), TC-017489 (step 3)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>100874876088515388112516722487623214476226590358648</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017521, TC-017521 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>114027919976527633382038549438407224498867427699400</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017673, TC-017675</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>125175426254501190497536827880382671034384734077421</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017650</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>146086888116653209284762231430807624506096200061080</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017436, TC-017436 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>173922512391334398180309357272791310906895981040559</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017520, TC-017520 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>181430376597005416191402522116982670666763081482889</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017439, TC-017439 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>197940880449798759479401347085579547750408297074236</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017613, TC-017615</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>198313772392887890015353868827850873390978844081119</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017685</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>214803378436274364711544064112832487476348676120109</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017420, TC-017421</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>218213041522507562821851225866096561697232378800092</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017661, TC-017663</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>228248832229844812213431160368403688261412191764466</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017501</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>228472872964134965469049798311463832366160303611544</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017483, TC-017483 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>250303885265508073483670457606900389159535907898675</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017500</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>264549459964742447711939257497154032846078962575095</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017597</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>278081607207469938614961167163603097299741802191687</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017522</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>298160657096120730433079228671132330018290610290372</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017610</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>307452609034170942338360520148100474867744506703543</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017598</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>323814857053996828770390374125355934529603424736412</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017625, TC-017627</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>324643199515183214156661288276324135250959463183940</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017637, TC-017639</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>338424042428641240347039887084444332501433451994318</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017634</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>358994543146078179853333218442900986984699110429353</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017600, TC-017600 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>369880435224101783625194910296672585507072362494958</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017486, TC-017486 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>370118005191114712474543381854950438265549711448238</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017626</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>376308088953061263657182841144270797472166747226714</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017647</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>391439833360410235297156370003074635887251635311706</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-017437, TC-017437 (step 2), TC-017437 (step 3), TC-017437 (step 4)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>403616141247576809248648576418610300286536900890693</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017525, TC-017525 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>409266675808641942136104066463099617380179575455670</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017649, TC-017651</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>409309482284969012135422447687491997957103770897641</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017491, TC-017491 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>434564177919407729245848112172247545621484554806468</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017433, TC-017433 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>436863845784369178077102385665028516175705630634542</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017487, TC-017487 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>441662102377905566111554811850800544035504437436895</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017528, TC-017528 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>442289641415500967779125163858352498025630030853788</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017424, TC-017424 (step 2), TC-017424 (step 3)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>447706763696070264046217641674379810973304333182973</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017524, TC-017524 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>452331857578515574582004357020908658777834013538080</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017658</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>453539686042846801550250344388481991106798365196503</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017518, TC-017518 (step 2), TC-017518 (step 3)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>497185648274613591662115773729682049725439478532218</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017435, TC-017435 (step 2), TC-017435 (step 3)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>506072723617961399614774528354875203976979338143487</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017427, TC-017427 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>507865307883659390254021269169308834949182439124038</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017488 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>527786316524644001097096127808709047939685186905914</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017662</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>538400411362888140417762492491695649138339533351087</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017423, TC-017423 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>564320141923931765736541377385118678192610820020365</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017488</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>575807698517613115637416638718373386912047651589836</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017516, TC-017516 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>576716649188318411633802812838774061899211422997870</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017638</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>581404123658960597502290904359367009649863365725584</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017484, TC-017484 (step 2), TC-017484 (step 3)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>587490408532510953554392906329452951839345205355173</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017499</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>593621203437784661749097415403370257417954118744555</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-017426, TC-017426 (step 2), TC-017426 (step 3), TC-017426 (step 4)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>595088455870869323946131191444343422902803544530322</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017429</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>597258110626024633068732209479008367653925284495603</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017490, TC-017490 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>624140591843950180930028731974652839621186985659330</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-017465, TC-017467, TC-017468, TC-017469, TC-017471, TC-017472, TC-017476, TC-017477, TC-017478, TC-017479, TC-017480, TC-017481, TC-017496, TC-017498</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>653195274213858336200305555208990824733033549819473</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017422, TC-017422 (step 2)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>682460026233853380991749372587220552794098624403231</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017670</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>691068069377305363933786595820329687673298950927281</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017440</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>700199277039992440879092371003002827447499978057317</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017425, TC-017425 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>710461788492287357460893923598434111985152989363214</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017646</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>712420289685225058989785801839851869973588358164083</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-017502, TC-017504, TC-017505, TC-017506, TC-017508, TC-017509, TC-017513, TC-017514, TC-017515, TC-017529, TC-017530, TC-017532</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>721112482068059658703574441914785430141422851317781</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017526</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>726111801828554048465832718593494041282447512315109</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017659</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>768106416189571512029707477245273475658123735774445</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017428, TC-017428 (step 2)</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>776276422215179307261153609433068458489143492020916</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017438, TC-017438 (step 2)</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>779580594000264598138772439599144290454307511821041</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017602</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>789999210745746241901874596242888015291100830761354</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017434, TC-017434 (step 2)</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>795714953584339702566141619676193015031030904967559</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017671</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>884334832197145792107778805935554364909051784446054</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017431, TC-017432, TC-017442</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>892019353192873446993898272646778288932039323955033</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017494, TC-017494 (step 2)</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>896177640818662502449447777394575004564629585879451</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017482, TC-017482 (step 2)</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>897247445007033109039277235572152971876575021143501</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017614</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>907488571797408157164392827920225266767459975035788</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017635</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>912939811483402562571073648391664589240865700458074</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017522 (step 2)</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>915185348433218173129885609833328660112860635288854</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017611</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>938042780601244372517220502819925731576038955263365</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017622</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>974495063757101091854923773049826773898252039208176</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017517, TC-017517 (step 2)</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>975493062866707399013619832162405177249252314781124</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017684</td></tr></tbody></table>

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

**52 test cases · 52 test data files** (52 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 37 · `requires_review` 52<br>**Example:** **TC-017427**<br>**Test case IDs:** TC-017427..TC-017429, TC-017438..TC-017440, TC-017450..TC-017452, TC-017461..TC-017463, TC-017490..TC-017492, TC-017524..TC-017526, TC-017556..TC-017558, TC-017588..TC-017590, TC-017598, TC-017602, TC-017605, TC-017608, TC-017611, TC-017614, TC-017617, TC-017620, TC-017623, TC-017626, TC-017629, TC-017632, TC-017635, TC-017638, TC-017641, TC-017644, TC-017647, TC-017650, TC-017653, TC-017656, TC-017659, TC-017662, TC-017665, TC-017668, TC-017671, TC-017674, TC-017677, TC-017680<br>

<details><summary>All 52 test cases (ID - name)</summary>

• **TC-017427** (BR61_TS1_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017428 (BR61_TS1_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017429 (BR61_TS1_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017438 (BR61_TS2_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017439 (BR61_TS2_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017440 (BR61_TS2_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017450 (BR61_TS3_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017451 (BR61_TS3_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017452 (BR61_TS3_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017461 (BR61_TS4_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017462 (BR61_TS4_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017463 (BR61_TS4_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017490 (BR61_TS5_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-017491 (BR61_TS5_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017492 (BR61_TS5_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-017524 (BR61_TS6_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017525 (BR61_TS6_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017526 (BR61_TS6_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017556 (BR61_TS7_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017557 (BR61_TS7_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017558 (BR61_TS7_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017588 (BR61_TS8_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017589 (BR61_TS8_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017590 (BR61_TS8_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017598 (BR61_TS9_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017602 (BR61_TS10_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017605 (BR61_TS11_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017608 (BR61_TS12_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017611 (BR61_TS13_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017614 (BR61_TS14_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017617 (BR61_TS15_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017620 (BR61_TS16_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017623 (BR61_TS17_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-017626 (BR61_TS18_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017629 (BR61_TS19_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017632 (BR61_TS20_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017635 (BR61_TS21_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-017638 (BR61_TS22_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017641 (BR61_TS23_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017644 (BR61_TS24_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017647 (BR61_TS25_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-017650 (BR61_TS26_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017653 (BR61_TS27_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017656 (BR61_TS28_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017659 (BR61_TS29_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017662 (BR61_TS30_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017665 (BR61_TS31_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017668 (BR61_TS32_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017671 (BR61_TS33_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017674 (BR61_TS34_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017677 (BR61_TS35_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017680 (BR61_TS36_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-017427** (BR61_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017427.step1.purchase.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017427.step1.purchase.json>))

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
      "AccountNumber": "579441656670976343969542",
      "CardDiscretionaryBlockData": "506072723617961399614774528354875203976979338143487",
      "EncryptedPINBlockData": "E6CAB511D2B5838BF54D71FD0538913C7682",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174271",
      "ApprovalNumber": "511JCM",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-017427.step2.reversal.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017427.step2.reversal.json>))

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
      "AccountNumber": "579441656670976343969542",
      "CardDiscretionaryBlockData": "506072723617961399614774528354875203976979338143487",
      "EncryptedPINBlockData": "30A4D3B9C8AE31E19247F578DB9C0547216F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174271",
      "ApprovalNumber": "IV59FZ",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-017427.step3.totals.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017427.step3.totals.json>))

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
      "HardwareVersion": "19I6DUUH",
      "SoftwareVersion": "7JEV3AXG",
      "FirmwareVersion": "2RTWO589",
      "SequenceNumber": "174272",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-017427.step3.totals.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017427.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 52 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>52</td><td>TC-017427 (step 3), TC-017428 (step 3), TC-017429 (step 2), TC-017438 (step 3), TC-017439 (step 3), TC-017440 (step 2), TC-017450 (step 3), TC-017451 (step 3), TC-017452 (step 2), TC-017461 (step 3), TC-017462 (step 3), TC-017463 (step 2), TC-017490 (step 3), TC-017491 (step 3), TC-017492 (step 2), TC-017524 (step 3), TC-017525 (step 3), TC-017526 (step 2), TC-017556 (step 3), TC-017557 (step 3), TC-017558 (step 2), TC-017588 (step 3), TC-017589 (step 3), TC-017590 (step 2), TC-017598 (step 2), TC-017602 (step 2), TC-017605 (step 2), TC-017608 (step 2), TC-017611 (step 2), TC-017614 (step 2), TC-017617 (step 2), TC-017620 (step 2), TC-017623 (step 2), TC-017626 (step 2), TC-017629 (step 2), TC-017632 (step 2), TC-017635 (step 2), TC-017638 (step 2), TC-017641 (step 2), TC-017644 (step 2), TC-017647 (step 2), TC-017650 (step 2), TC-017653 (step 2), TC-017656 (step 2), TC-017659 (step 2), TC-017662 (step 2), TC-017665 (step 2), TC-017668 (step 2), TC-017671 (step 2), TC-017674 (step 2), TC-017677 (step 2), TC-017680 (step 2)</td></tr></tbody></table>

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 19 · `requires_review` 44<br>**Example:** **TC-017420**<br>**Test case IDs:** TC-017420..TC-017429, TC-017431..TC-017440, TC-017442..TC-017464, TC-017499<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-017420** (BR61_TS1_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-017421 (BR61_TS1_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-017422 (BR61_TS1_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-017423 (BR61_TS1_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-017424 (BR61_TS1_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-017425 (BR61_TS1_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-017426 (BR61_TS1_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-017427 (BR61_TS1_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017428 (BR61_TS1_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017429 (BR61_TS1_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017431 (BR61_TS2_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017432 (BR61_TS2_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017433 (BR61_TS2_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017434 (BR61_TS2_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017435 (BR61_TS2_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017436 (BR61_TS2_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017437 (BR61_TS2_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017438 (BR61_TS2_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017439 (BR61_TS2_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017440 (BR61_TS2_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017442 (BR61_TS2_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017443 (BR61_TS3_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017444 (BR61_TS3_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017445 (BR61_TS3_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017446 (BR61_TS3_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017447 (BR61_TS3_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017448 (BR61_TS3_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017449 (BR61_TS3_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017450 (BR61_TS3_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017451 (BR61_TS3_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017452 (BR61_TS3_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017453 (BR61_TS3_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017454 (BR61_TS4_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017455 (BR61_TS4_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017456 (BR61_TS4_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017457 (BR61_TS4_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017458 (BR61_TS4_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017459 (BR61_TS4_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017460 (BR61_TS4_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017461 (BR61_TS4_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017462 (BR61_TS4_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017463 (BR61_TS4_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017464 (BR61_TS4_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017499 (BR61_TS5_TC27) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-017420** (BR61_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017420.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017420.json>))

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
      "AccountNumber": "783811702986498433777039",
      "CardDiscretionaryBlockData": "214803378436274364711544064112832487476348676120109",
      "EncryptedPINBlockData": "BCDC883E922987F650A82A3B3E227B5E02C9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174201",
      "ApprovalNumber": "Z8HZ7V",  // ❌ ACTUAL "Z8HZ7V" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `Z8HZ7V` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-017420.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017420.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0TC0DN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017457</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1MQ2VB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017459</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2O8L8F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017424</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>30ZBQ0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017426</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3W5SGJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017439</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>511JCM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017427</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5F3C1H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017447 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5FM02G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017422</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5QQ749</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017437</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8TZDTD</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-017443, TC-017444, TC-017453</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AYK0Z5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017435 (step 3)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CKF0PS</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-017431, TC-017432, TC-017442</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ECIM0B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017461</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F1GT9H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017452</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FPHTIK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017458 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G7M3TO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017458</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GJ48OX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017440</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GKFCHM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017423</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I6S6X3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017460</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IRRBXP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017456</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JMB4IF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017450</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KB5CZ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017449</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LEEZ01</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017451</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LT1RA0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017424 (step 3)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O0MBPC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017435</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OPYDK8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017448</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q4UXYN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017438</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QP9F25</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017463</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R0N2MH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017433</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RE4KP6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017447</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>REN2IJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017462</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S871N8</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-017454, TC-017455, TC-017464</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T01RB3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017499</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UKKR9Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017428</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UQBGE6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017425</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X1JEZG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017429</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XREOUV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017434</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Z0QM1U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017446</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Z8HZ7V</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-017420, TC-017421</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZOUV99</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017445</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZV0FGU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017436</td></tr></tbody></table>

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-017491**<br>**Test case IDs:** TC-017491, TC-017525, TC-017557, TC-017589, TC-017611, TC-017614, TC-017617, TC-017620<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-017491** (BR61_TS5_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017525 (BR61_TS6_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017557 (BR61_TS7_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017589 (BR61_TS8_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017611 (BR61_TS13_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017614 (BR61_TS14_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017617 (BR61_TS15_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017620 (BR61_TS16_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-017491** (BR61_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-017491.step1.auth-only.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017491.step1.auth-only.json>))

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
      "AccountNumber": "366943294927831449982770",
      "CardDiscretionaryBlockData": "409309482284969012135422447687491997957103770897641",
      "EncryptedPINBlockData": "D6A0A46D83CFFC26BF61804782C6A1CBB93A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174911",
      "ApprovalNumber": "FWDBSD",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-017491.step2.completion.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017491.step2.completion.json>))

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
      "AccountNumber": "366943294927831449982770",
      "CardDiscretionaryBlockData": "409309482284969012135422447687491997957103770897641",
      "EncryptedPINBlockData": "A4E7FA0F57314BF5B9896846A7C110893B80",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174911",
      "ApprovalNumber": "NI32IC",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-017491.step3.totals.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017491.step3.totals.json>))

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
      "HardwareVersion": "2LQ3S9NU",
      "SoftwareVersion": "X7XUW1SV",
      "FirmwareVersion": "PRUN7HLP",
      "SequenceNumber": "174912",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "0435",  // ❌ ACTUAL "0435" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `0435` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '0435' is not a Card Label code<br><br>**Check by hand:** [TD-TC-017491.step3.totals.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017491.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0435</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017491 (step 3)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2550</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017620 (step 2)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4828</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017589 (step 3)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4862</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017614 (step 2)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5096</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017617 (step 2)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5947</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017557 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6401</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017525 (step 3)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6479</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-017611 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-017498**<br>**Test case IDs:** TC-017498, TC-017532, TC-017564, TC-017596<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-017498** (BR61_TS5_TC26) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-017532 (BR61_TS6_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017564 (BR61_TS7_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017596 (BR61_TS8_TC26) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-017498** (BR61_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-017498.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017498.json>))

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
      "AccountNumber": "759397435328791696780592",
      "CardDiscretionaryBlockData": "624140591843950180930028731974652839621186985659330",
      "EncryptedPINBlockData": "BFCE662FBD5DBFE5FC0DF262B781F82DD0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174981",
      "ApprovalNumber": "T01RB3",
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
          "VariableInformation": "7798"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-017498.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017498.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-017498, TC-017532, TC-017564, TC-017596</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-017579**<br>**Test case IDs:** TC-017579<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-017579** (BR61_TS8_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-017579** (BR61_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-017579.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017579.json>))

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
      "AccountNumber": "642192521773035549658643",
      "CardDiscretionaryBlockData": "340515503896938613120598622839313767554118294458131",
      "EncryptedPINBlockData": "6D20B0022EE7D199314017A4F47A82F18B8D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "175791",
      "ApprovalNumber": "YN5RJK",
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
      "TokenPANSuffix": "7062",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-017579.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017579.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-017579</td></tr></tbody></table>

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-017499**<br>**Test case IDs:** TC-017499..TC-017501<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-017499** (BR61_TS5_TC27) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017500 (BR61_TS5_TC28) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017501 (BR61_TS5_TC29) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-014` · High

</td>
<td align="left" valign="top">

**Test cases for stored value card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for stored value card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Stored value test cases use Mail/Phone (6/B) and Account Verification (A, listed only for InComm), which 10.7.3 (p.128) does not list.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following point-of-sale transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following customer-activated transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
<td align="left" valign="top">

**Worked example - TC-017499** (BR61_TS5_TC27) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-017499.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017499.json>))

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
      "AccountNumber": "413107207108405571499591",
      "CardDiscretionaryBlockData": "587490408532510953554392906329452951839345205355173",
      "EncryptedPINBlockData": "1133E9F67ECF5B40ADC01F86E0D6F7007144",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174991",
      "ApprovalNumber": "T01RB3",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for stored value card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.128](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-014 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-017499</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-017501</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-017500</td></tr></tbody></table>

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

**189 test cases · 214 test data files** (155 positive / 34 negative)<br>**DEV status of these test cases:** `pending_sme` 189 · `needs_client_input` 130 · `requires_review` 189<br>**Example:** **TC-017465**<br>**Test case IDs:** TC-017422, TC-017427, TC-017433, TC-017438, TC-017445, TC-017450, TC-017456, TC-017461, TC-017465, TC-017467..TC-017469, TC-017471..TC-017472, TC-017476..TC-017492, TC-017494, TC-017496, TC-017498..TC-017502, TC-017504..TC-017506, TC-017508..TC-017509, TC-017513..TC-017526, TC-017528..TC-017530, TC-017532..TC-017533, TC-017535..TC-017537, TC-017539..TC-017540, TC-017544..TC-017558, TC-017560..TC-017562, TC-017564..TC-017565, TC-017567..TC-017569, TC-017571..TC-017572, TC-017576..TC-017590, TC-017592..TC-017594, TC-017596..TC-017598, TC-017600..TC-017611, TC-017613..TC-017623, TC-017625..TC-017635, TC-017637..TC-017647, TC-017649..TC-017659, TC-017661..TC-017671, TC-017673..TC-017681<br>

<details><summary>All 189 test cases (ID - name)</summary>

• TC-017422 (BR61_TS1_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-017427 (BR61_TS1_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017433 (BR61_TS2_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017438 (BR61_TS2_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017445 (BR61_TS3_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017450 (BR61_TS3_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017456 (BR61_TS4_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017461 (BR61_TS4_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-017465** (BR61_TS5_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-017467 (BR61_TS5_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-017468 (BR61_TS5_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-017469 (BR61_TS5_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-017471 (BR61_TS5_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-017472 (BR61_TS5_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-017476 (BR61_TS5_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-017477 (BR61_TS5_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-017478 (BR61_TS5_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-017479 (BR61_TS5_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-017480 (BR61_TS5_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-017481 (BR61_TS5_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-017482 (BR61_TS5_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-017483 (BR61_TS5_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-017484 (BR61_TS5_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-017485 (BR61_TS5_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-017486 (BR61_TS5_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-017487 (BR61_TS5_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-017488 (BR61_TS5_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-017489 (BR61_TS5_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-017490 (BR61_TS5_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-017491 (BR61_TS5_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017492 (BR61_TS5_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-017494 (BR61_TS5_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-017496 (BR61_TS5_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-017498 (BR61_TS5_TC26) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-017499 (BR61_TS5_TC27) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017500 (BR61_TS5_TC28) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017501 (BR61_TS5_TC29) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-017502 (BR61_TS6_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-017504 (BR61_TS6_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-017505 (BR61_TS6_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017506 (BR61_TS6_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-017508 (BR61_TS6_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017509 (BR61_TS6_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-017513 (BR61_TS6_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-017514 (BR61_TS6_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-017515 (BR61_TS6_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-017516 (BR61_TS6_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-017517 (BR61_TS6_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-017518 (BR61_TS6_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017519 (BR61_TS6_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017520 (BR61_TS6_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-017521 (BR61_TS6_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-017522 (BR61_TS6_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-017523 (BR61_TS6_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-017524 (BR61_TS6_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017525 (BR61_TS6_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017526 (BR61_TS6_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017528 (BR61_TS6_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-017529 (BR61_TS6_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017530 (BR61_TS6_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017532 (BR61_TS6_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017533 (BR61_TS7_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-017535 (BR61_TS7_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-017536 (BR61_TS7_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017537 (BR61_TS7_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-017539 (BR61_TS7_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017540 (BR61_TS7_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-017544 (BR61_TS7_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-017545 (BR61_TS7_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-017546 (BR61_TS7_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-017547 (BR61_TS7_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-017548 (BR61_TS7_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-017549 (BR61_TS7_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-017550 (BR61_TS7_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017551 (BR61_TS7_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017552 (BR61_TS7_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-017553 (BR61_TS7_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-017554 (BR61_TS7_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-017555 (BR61_TS7_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-017556 (BR61_TS7_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017557 (BR61_TS7_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017558 (BR61_TS7_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017560 (BR61_TS7_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-017561 (BR61_TS7_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017562 (BR61_TS7_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017564 (BR61_TS7_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017565 (BR61_TS8_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-017567 (BR61_TS8_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-017568 (BR61_TS8_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017569 (BR61_TS8_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-017571 (BR61_TS8_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017572 (BR61_TS8_TC7) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-017576 (BR61_TS8_TC8) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-017577 (BR61_TS8_TC9) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-017578 (BR61_TS8_TC10) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-017579 (BR61_TS8_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-017580 (BR61_TS8_TC12) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-017581 (BR61_TS8_TC13) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-017582 (BR61_TS8_TC14) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017583 (BR61_TS8_TC15) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-017584 (BR61_TS8_TC16) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-017585 (BR61_TS8_TC17) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-017586 (BR61_TS8_TC18) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-017587 (BR61_TS8_TC19) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-017588 (BR61_TS8_TC20) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017589 (BR61_TS8_TC21) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017590 (BR61_TS8_TC22) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017592 (BR61_TS8_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-017593 (BR61_TS8_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017594 (BR61_TS8_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017596 (BR61_TS8_TC26) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017597 (BR61_TS9_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-017598 (BR61_TS9_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017600 (BR61_TS9_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-017601 (BR61_TS10_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017602 (BR61_TS10_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017603 (BR61_TS10_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017604 (BR61_TS11_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017605 (BR61_TS11_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017606 (BR61_TS11_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017607 (BR61_TS12_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017608 (BR61_TS12_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017609 (BR61_TS12_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017610 (BR61_TS13_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-017611 (BR61_TS13_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017613 (BR61_TS14_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-017614 (BR61_TS14_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017615 (BR61_TS14_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017616 (BR61_TS15_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-017617 (BR61_TS15_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017618 (BR61_TS15_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017619 (BR61_TS16_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-017620 (BR61_TS16_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017621 (BR61_TS16_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017622 (BR61_TS17_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-017623 (BR61_TS17_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-017625 (BR61_TS18_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-017626 (BR61_TS18_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017627 (BR61_TS18_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017628 (BR61_TS19_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-017629 (BR61_TS19_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017630 (BR61_TS19_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017631 (BR61_TS20_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-017632 (BR61_TS20_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017633 (BR61_TS20_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017634 (BR61_TS21_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-017635 (BR61_TS21_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-017637 (BR61_TS22_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-017638 (BR61_TS22_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017639 (BR61_TS22_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017640 (BR61_TS23_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-017641 (BR61_TS23_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017642 (BR61_TS23_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017643 (BR61_TS24_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-017644 (BR61_TS24_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017645 (BR61_TS24_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017646 (BR61_TS25_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-017647 (BR61_TS25_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-017649 (BR61_TS26_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-017650 (BR61_TS26_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017651 (BR61_TS26_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-017652 (BR61_TS27_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-017653 (BR61_TS27_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017654 (BR61_TS27_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-017655 (BR61_TS28_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-017656 (BR61_TS28_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017657 (BR61_TS28_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-017658 (BR61_TS29_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-017659 (BR61_TS29_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017661 (BR61_TS30_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-017662 (BR61_TS30_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017663 (BR61_TS30_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-017664 (BR61_TS31_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-017665 (BR61_TS31_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017666 (BR61_TS31_TC4) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-017667 (BR61_TS32_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-017668 (BR61_TS32_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017669 (BR61_TS32_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-017670 (BR61_TS33_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-017671 (BR61_TS33_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-017673 (BR61_TS34_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-017674 (BR61_TS34_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017675 (BR61_TS34_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017676 (BR61_TS35_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-017677 (BR61_TS35_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017678 (BR61_TS35_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017679 (BR61_TS36_TC1) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-017680 (BR61_TS36_TC2) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017681 (BR61_TS36_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-017465** (BR61_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-017465.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017465.json>))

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
      "AccountNumber": "759397435328791696780592",
      "CardDiscretionaryBlockData": "624140591843950180930028731974652839621186985659330",
      "EncryptedPINBlockData": "BFCE662FBD5DBFE5FC0DF262B781F82DD0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174651",
      "ApprovalNumber": "T01RB3",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-017465.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017465.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 214 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>214</td><td>TC-017422 (step 2), TC-017427 (step 2), TC-017433 (step 2), TC-017438 (step 2), TC-017445 (step 2), TC-017450 (step 2), TC-017456 (step 2), TC-017461 (step 2), TC-017465, TC-017467, TC-017468, TC-017469, TC-017471, TC-017472, TC-017476, TC-017477, TC-017478, TC-017479, TC-017480, TC-017481, TC-017482, TC-017482 (step 2), TC-017483, TC-017484, TC-017484 (step 3), TC-017485, TC-017486, TC-017487, TC-017488, TC-017488 (step 2), TC-017489, TC-017489 (step 2), TC-017489 (step 3), TC-017490, TC-017490 (step 2), TC-017491, TC-017492, TC-017494, TC-017496, TC-017498, TC-017499, TC-017500, TC-017501, TC-017502, TC-017504, TC-017505, TC-017506, TC-017508, TC-017509, TC-017513, TC-017514, TC-017515, TC-017516, TC-017516 (step 2), TC-017517, TC-017518, TC-017518 (step 3), TC-017519, TC-017520, TC-017521, TC-017522, TC-017522 (step 2), TC-017523, TC-017523 (step 2), TC-017523 (step 3), TC-017524, TC-017524 (step 2), TC-017525, TC-017526, TC-017528, TC-017529, TC-017530, TC-017532, TC-017533, TC-017535, TC-017536, TC-017537, TC-017539, TC-017540, TC-017544, TC-017545, TC-017546, TC-017547, TC-017548, TC-017548 (step 2), TC-017549, TC-017550, TC-017550 (step 3), TC-017551, TC-017552, TC-017553, TC-017554, TC-017554 (step 2), TC-017555, TC-017555 (step 2), TC-017555 (step 3), TC-017556, TC-017556 (step 2), TC-017557, TC-017558, TC-017560, TC-017561, TC-017562, TC-017564, TC-017565, TC-017567, TC-017568, TC-017569, TC-017571, TC-017572, TC-017576, TC-017577, TC-017578, TC-017579, TC-017580, TC-017580 (step 2), TC-017581, TC-017582, TC-017582 (step 3), TC-017583, TC-017584, TC-017585, TC-017586, TC-017586 (step 2), TC-017587, TC-017587 (step 2), TC-017587 (step 3), TC-017588, TC-017588 (step 2), TC-017589, TC-017590, TC-017592, TC-017593, TC-017594, TC-017596, TC-017597, TC-017598, TC-017600, TC-017600 (step 2), TC-017601, TC-017602, TC-017603, TC-017604, TC-017605, TC-017606, TC-017607, TC-017608, TC-017609, TC-017610, TC-017611, TC-017613, TC-017614, TC-017615, TC-017616, TC-017617, TC-017618, TC-017619, TC-017620, TC-017621, TC-017622, TC-017623, TC-017625, TC-017626, TC-017627, TC-017628, TC-017629, TC-017630, TC-017631, TC-017632, TC-017633, TC-017634, TC-017635, TC-017637, TC-017638, TC-017639, TC-017640, TC-017641, TC-017642, TC-017643, TC-017644, TC-017645, TC-017646, TC-017647, TC-017649, TC-017650, TC-017651, TC-017652, TC-017653, TC-017654, TC-017655, TC-017656, TC-017657, TC-017658, TC-017659, TC-017661, TC-017662, TC-017663, TC-017664, TC-017665, TC-017666, TC-017667, TC-017668, TC-017669, TC-017670, TC-017671, TC-017673, TC-017674, TC-017675, TC-017676, TC-017677, TC-017678, TC-017679, TC-017680, TC-017681</td></tr></tbody></table>

</details>

---

## Defect 10: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-017471**<br>**Test case IDs:** TC-017471, TC-017508, TC-017539, TC-017571<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-017471** (BR61_TS5_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-017508 (BR61_TS6_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017539 (BR61_TS7_TC5) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017571 (BR61_TS8_TC6) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-017471** (BR61_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-017471.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017471.json>))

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
      "AccountNumber": "759397435328791696780592",
      "CardDiscretionaryBlockData": "624140591843950180930028731974652839621186985659330",
      "EncryptedPINBlockData": "BFCE662FBD5DBFE5FC0DF262B781F82DD0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174711",
      "ApprovalNumber": "T01RB3",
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
          "VariableInformation": "84667142"  // ❌ ACTUAL "84667142" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `84667142` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '84667142' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-017471.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017471.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>12779322</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-017571</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>71625754</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-017508</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>74559033</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-017539</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>84667142</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-017471</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-017496**<br>**Test case IDs:** TC-017496, TC-017530, TC-017562, TC-017594<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-017496** (BR61_TS5_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-017530 (BR61_TS6_TC23) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017562 (BR61_TS7_TC24) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017594 (BR61_TS8_TC25) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-017496** (BR61_TS5_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-017496.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017496.json>))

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
      "AccountNumber": "759397435328791696780592",
      "CardDiscretionaryBlockData": "624140591843950180930028731974652839621186985659330",
      "EncryptedPINBlockData": "BFCE662FBD5DBFE5FC0DF262B781F82DD0D8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "174961",
      "ApprovalNumber": "T01RB3",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-017496.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017496.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-017496, TC-017530, TC-017562, TC-017594</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-017579**<br>**Test case IDs:** TC-017579<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-017579** (BR61_TS8_TC11) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-017579** (BR61_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-017579.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017579.json>))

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
      "AccountNumber": "642192521773035549658643",
      "CardDiscretionaryBlockData": "340515503896938613120598622839313767554118294458131",
      "EncryptedPINBlockData": "6D20B0022EE7D199314017A4F47A82F18B8D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "175791",
      "ApprovalNumber": "YN5RJK",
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
      "TokenPANSuffix": "7062",  // ❌ ACTUAL "7062" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `7062` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-017579.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017579.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>7062</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-017579</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-017600**<br>**Test case IDs:** TC-017600<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-017600** (BR61_TS9_TC3) - BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-017600** (BR61_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-017600.step1.return.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017600.step1.return.json>))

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
      "AccountNumber": "781540113917788253958218",
      "CardDiscretionaryBlockData": "358994543146078179853333218442900986984699110429353",
      "EncryptedPINBlockData": "4265D4891D10726B0D2C02024AB0DF46DA3D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "176001",
      "ApprovalNumber": "EPS7NY",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-017600.step2.void-return.json](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_data/TD-TC-017600.step2.void-return.json>))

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
      "AccountNumber": "781540113917788253958218",
      "CardDiscretionaryBlockData": "358994543146078179853333218442900986984699110429353",
      "EncryptedPINBlockData": "427CA38F6A56D7F63D8F87E2F4751D3CC4FC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "176001",
      "ApprovalNumber": "3A4DW9",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-017600 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011506Z` · 2026-12-13 01:15 UTC
