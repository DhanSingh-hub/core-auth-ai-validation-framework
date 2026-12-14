# Full-run-11_Dec - paypoint_stored_value (BR52 BUYPASS ATL105 PayPoint Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/paypoint_stored_value](<../../../Full-run-11_Dec/paypoint_stored_value>) - BR `paypoint_stored_value` (BR52 BUYPASS ATL105 PayPoint Stored Value, build `full-atl105-0afa4d9656`), validated only from this run's own files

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
<tr><td>7</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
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

**224 test cases · 321 test data files** (187 positive / 37 negative)<br>**DEV status of these test cases:** `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224<br>**Example:** **TC-015295**<br>**Test case IDs:** TC-015295..TC-015304, TC-015306..TC-015315, TC-015317..TC-015340, TC-015342..TC-015344, TC-015346..TC-015347, TC-015351..TC-015367, TC-015369, TC-015371, TC-015373..TC-015377, TC-015379..TC-015381, TC-015383..TC-015384, TC-015388..TC-015401, TC-015403..TC-015405, TC-015407..TC-015408, TC-015410..TC-015412, TC-015414..TC-015415, TC-015419..TC-015433, TC-015435..TC-015437, TC-015439..TC-015440, TC-015442..TC-015444, TC-015446..TC-015447, TC-015451..TC-015465, TC-015467..TC-015469, TC-015471..TC-015473, TC-015475..TC-015486, TC-015488..TC-015498, TC-015500..TC-015510, TC-015512..TC-015522, TC-015524..TC-015534, TC-015536..TC-015546, TC-015548..TC-015556<br>

<details><summary>All 224 test cases (ID - name)</summary>

• **TC-015295** (BR52_TS1_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015296 (BR52_TS1_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015297 (BR52_TS1_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015298 (BR52_TS1_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015299 (BR52_TS1_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015300 (BR52_TS1_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015301 (BR52_TS1_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015302 (BR52_TS1_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015303 (BR52_TS1_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015304 (BR52_TS1_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015306 (BR52_TS2_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015307 (BR52_TS2_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015308 (BR52_TS2_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015309 (BR52_TS2_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015310 (BR52_TS2_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015311 (BR52_TS2_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015312 (BR52_TS2_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015313 (BR52_TS2_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015314 (BR52_TS2_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015315 (BR52_TS2_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015317 (BR52_TS2_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015318 (BR52_TS3_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015319 (BR52_TS3_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015320 (BR52_TS3_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015321 (BR52_TS3_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015322 (BR52_TS3_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015323 (BR52_TS3_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015324 (BR52_TS3_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015325 (BR52_TS3_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015326 (BR52_TS3_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015327 (BR52_TS3_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015328 (BR52_TS3_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015329 (BR52_TS4_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015330 (BR52_TS4_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015331 (BR52_TS4_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015332 (BR52_TS4_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015333 (BR52_TS4_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015334 (BR52_TS4_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015335 (BR52_TS4_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015336 (BR52_TS4_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015337 (BR52_TS4_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015338 (BR52_TS4_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015339 (BR52_TS4_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015340 (BR52_TS5_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015342 (BR52_TS5_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015343 (BR52_TS5_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-015344 (BR52_TS5_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-015346 (BR52_TS5_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-015347 (BR52_TS5_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-015351 (BR52_TS5_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015352 (BR52_TS5_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-015353 (BR52_TS5_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-015354 (BR52_TS5_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-015355 (BR52_TS5_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-015356 (BR52_TS5_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015357 (BR52_TS5_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015358 (BR52_TS5_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015359 (BR52_TS5_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015360 (BR52_TS5_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015361 (BR52_TS5_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015362 (BR52_TS5_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015363 (BR52_TS5_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-015364 (BR52_TS5_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015365 (BR52_TS5_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015366 (BR52_TS5_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015367 (BR52_TS5_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015369 (BR52_TS5_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015371 (BR52_TS5_TC25) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-015373 (BR52_TS5_TC26) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-015374 (BR52_TS5_TC27) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015375 (BR52_TS5_TC28) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015376 (BR52_TS5_TC29) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015377 (BR52_TS6_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015379 (BR52_TS6_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015380 (BR52_TS6_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015381 (BR52_TS6_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-015383 (BR52_TS6_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015384 (BR52_TS6_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-015388 (BR52_TS6_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-015389 (BR52_TS6_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-015390 (BR52_TS6_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-015391 (BR52_TS6_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015392 (BR52_TS6_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015393 (BR52_TS6_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015394 (BR52_TS6_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015395 (BR52_TS6_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015396 (BR52_TS6_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015397 (BR52_TS6_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-015398 (BR52_TS6_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015399 (BR52_TS6_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015400 (BR52_TS6_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015401 (BR52_TS6_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015403 (BR52_TS6_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015404 (BR52_TS6_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015405 (BR52_TS6_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015407 (BR52_TS6_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015408 (BR52_TS7_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015410 (BR52_TS7_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015411 (BR52_TS7_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015412 (BR52_TS7_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-015414 (BR52_TS7_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015415 (BR52_TS7_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-015419 (BR52_TS7_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-015420 (BR52_TS7_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-015421 (BR52_TS7_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-015422 (BR52_TS7_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-015423 (BR52_TS7_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015424 (BR52_TS7_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015425 (BR52_TS7_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015426 (BR52_TS7_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015427 (BR52_TS7_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015428 (BR52_TS7_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015429 (BR52_TS7_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-015430 (BR52_TS7_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015431 (BR52_TS7_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015432 (BR52_TS7_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015433 (BR52_TS7_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015435 (BR52_TS7_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015436 (BR52_TS7_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015437 (BR52_TS7_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015439 (BR52_TS7_TC25) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015440 (BR52_TS8_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015442 (BR52_TS8_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015443 (BR52_TS8_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015444 (BR52_TS8_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-015446 (BR52_TS8_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015447 (BR52_TS8_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-015451 (BR52_TS8_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-015452 (BR52_TS8_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-015453 (BR52_TS8_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-015454 (BR52_TS8_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015455 (BR52_TS8_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015456 (BR52_TS8_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015457 (BR52_TS8_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015458 (BR52_TS8_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015459 (BR52_TS8_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015460 (BR52_TS8_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015461 (BR52_TS8_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-015462 (BR52_TS8_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015463 (BR52_TS8_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015464 (BR52_TS8_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015465 (BR52_TS8_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015467 (BR52_TS8_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015468 (BR52_TS8_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015469 (BR52_TS8_TC25) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015471 (BR52_TS8_TC26) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015472 (BR52_TS9_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-015473 (BR52_TS9_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015475 (BR52_TS9_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-015476 (BR52_TS10_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015477 (BR52_TS10_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015478 (BR52_TS10_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015479 (BR52_TS11_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015480 (BR52_TS11_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015481 (BR52_TS11_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015482 (BR52_TS12_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015483 (BR52_TS12_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015484 (BR52_TS12_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015485 (BR52_TS13_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-015486 (BR52_TS13_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015488 (BR52_TS14_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-015489 (BR52_TS14_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015490 (BR52_TS14_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015491 (BR52_TS15_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-015492 (BR52_TS15_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015493 (BR52_TS15_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015494 (BR52_TS16_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-015495 (BR52_TS16_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015496 (BR52_TS16_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015497 (BR52_TS17_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-015498 (BR52_TS17_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-015500 (BR52_TS18_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-015501 (BR52_TS18_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015502 (BR52_TS18_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015503 (BR52_TS19_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-015504 (BR52_TS19_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015505 (BR52_TS19_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015506 (BR52_TS20_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-015507 (BR52_TS20_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015508 (BR52_TS20_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015509 (BR52_TS21_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-015510 (BR52_TS21_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-015512 (BR52_TS22_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-015513 (BR52_TS22_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015514 (BR52_TS22_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015515 (BR52_TS23_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-015516 (BR52_TS23_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015517 (BR52_TS23_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015518 (BR52_TS24_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-015519 (BR52_TS24_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015520 (BR52_TS24_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015521 (BR52_TS25_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-015522 (BR52_TS25_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-015524 (BR52_TS26_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-015525 (BR52_TS26_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015526 (BR52_TS26_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-015527 (BR52_TS27_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-015528 (BR52_TS27_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015529 (BR52_TS27_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-015530 (BR52_TS28_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-015531 (BR52_TS28_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015532 (BR52_TS28_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-015533 (BR52_TS29_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-015534 (BR52_TS29_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-015536 (BR52_TS30_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-015537 (BR52_TS30_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015538 (BR52_TS30_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-015539 (BR52_TS31_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-015540 (BR52_TS31_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015541 (BR52_TS31_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-015542 (BR52_TS32_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-015543 (BR52_TS32_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015544 (BR52_TS32_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-015545 (BR52_TS33_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-015546 (BR52_TS33_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-015548 (BR52_TS34_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-015549 (BR52_TS34_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015550 (BR52_TS34_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015551 (BR52_TS35_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-015552 (BR52_TS35_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015553 (BR52_TS35_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015554 (BR52_TS36_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-015555 (BR52_TS36_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015556 (BR52_TS36_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-015295** (BR52_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015295.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015295.json>))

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
      "AccountNumber": "651254315941468758986604",
      "CardDiscretionaryBlockData": "117137469903445177939900723864209561521883388368720",
      "EncryptedPINBlockData": "F7E232C4EE2763575E61929A85F86ADEED7C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "152951",
      "ApprovalNumber": "91EHG6",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-015295.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015295.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 321 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-015429 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>9</td><td>TC-015491, TC-015492, TC-015493, TC-015527, TC-015528, TC-015529, TC-015539, TC-015540, TC-015541</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-015318, TC-015319, TC-015320, TC-015320 (step 2), TC-015321, TC-015321 (step 2), TC-015322, TC-015322 (step 2), TC-015322 (step 3), TC-015323, TC-015323 (step 2), TC-015324, TC-015324 (step 2), TC-015324 (step 3), TC-015324 (step 4), TC-015325, TC-015325 (step 2), TC-015326, TC-015326 (step 2), TC-015327, TC-015328, TC-015408, TC-015410, TC-015411, TC-015412, TC-015414, TC-015415, TC-015419, TC-015420, TC-015421, TC-015422, TC-015423, TC-015423 (step 2), TC-015424, TC-015424 (step 2), TC-015425, TC-015425 (step 2), TC-015425 (step 3), TC-015426, TC-015426 (step 2), TC-015426 (step 3), TC-015427, TC-015427 (step 2), TC-015428, TC-015428 (step 2), TC-015429, TC-015430, TC-015430 (step 2), TC-015430 (step 3), TC-015431, TC-015431 (step 2), TC-015432, TC-015432 (step 2), TC-015433, TC-015435, TC-015435 (step 2), TC-015436, TC-015437, TC-015439, TC-015479, TC-015480, TC-015481, TC-015503, TC-015504, TC-015505, TC-015515, TC-015516, TC-015517, TC-015551, TC-015552, TC-015553</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-015363 (step 2), TC-015397 (step 2), TC-015461 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>24</td><td>TC-015485, TC-015486, TC-015488, TC-015489, TC-015490, TC-015494, TC-015495, TC-015496, TC-015521, TC-015522, TC-015524, TC-015525, TC-015526, TC-015530, TC-015531, TC-015532, TC-015533, TC-015534, TC-015536, TC-015537, TC-015538, TC-015542, TC-015543, TC-015544</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>213</td><td>TC-015295, TC-015296, TC-015297, TC-015297 (step 2), TC-015298, TC-015298 (step 2), TC-015299, TC-015299 (step 2), TC-015299 (step 3), TC-015300, TC-015300 (step 2), TC-015301, TC-015301 (step 2), TC-015301 (step 3), TC-015301 (step 4), TC-015302, TC-015302 (step 2), TC-015303, TC-015303 (step 2), TC-015304, TC-015306, TC-015307, TC-015308, TC-015308 (step 2), TC-015309, TC-015309 (step 2), TC-015310, TC-015310 (step 2), TC-015310 (step 3), TC-015311, TC-015311 (step 2), TC-015312, TC-015312 (step 2), TC-015312 (step 3), TC-015312 (step 4), TC-015313, TC-015313 (step 2), TC-015314, TC-015314 (step 2), TC-015315, TC-015317, TC-015329, TC-015330, TC-015331, TC-015331 (step 2), TC-015332, TC-015332 (step 2), TC-015333, TC-015333 (step 2), TC-015333 (step 3), TC-015334, TC-015334 (step 2), TC-015335, TC-015335 (step 2), TC-015335 (step 3), TC-015335 (step 4), TC-015336, TC-015336 (step 2), TC-015337, TC-015337 (step 2), TC-015338, TC-015339, TC-015340, TC-015342, TC-015343, TC-015344, TC-015346, TC-015347, TC-015351, TC-015352, TC-015353, TC-015354, TC-015355, TC-015356, TC-015357, TC-015357 (step 2), TC-015358, TC-015358 (step 2), TC-015359, TC-015359 (step 2), TC-015359 (step 3), TC-015360, TC-015360 (step 2), TC-015360 (step 3), TC-015361, TC-015361 (step 2), TC-015362, TC-015362 (step 2), TC-015363, TC-015364, TC-015364 (step 2), TC-015364 (step 3), TC-015365, TC-015365 (step 2), TC-015366, TC-015366 (step 2), TC-015367, TC-015369, TC-015369 (step 2), TC-015371, TC-015373, TC-015374, TC-015375, TC-015376, TC-015377, TC-015379, TC-015380, TC-015381, TC-015383, TC-015384, TC-015388, TC-015389, TC-015390, TC-015391, TC-015391 (step 2), TC-015392, TC-015392 (step 2), TC-015393, TC-015393 (step 2), TC-015393 (step 3), TC-015394, TC-015394 (step 2), TC-015394 (step 3), TC-015395, TC-015395 (step 2), TC-015396, TC-015396 (step 2), TC-015397, TC-015398, TC-015398 (step 2), TC-015398 (step 3), TC-015399, TC-015399 (step 2), TC-015400, TC-015400 (step 2), TC-015401, TC-015403, TC-015403 (step 2), TC-015404, TC-015405, TC-015407, TC-015440, TC-015442, TC-015443, TC-015444, TC-015446, TC-015447, TC-015451, TC-015452, TC-015453, TC-015454, TC-015455, TC-015455 (step 2), TC-015456, TC-015456 (step 2), TC-015457, TC-015457 (step 2), TC-015457 (step 3), TC-015458, TC-015458 (step 2), TC-015458 (step 3), TC-015459, TC-015459 (step 2), TC-015460, TC-015460 (step 2), TC-015461, TC-015462, TC-015462 (step 2), TC-015462 (step 3), TC-015463, TC-015463 (step 2), TC-015464, TC-015464 (step 2), TC-015465, TC-015467, TC-015467 (step 2), TC-015468, TC-015469, TC-015471, TC-015472, TC-015473, TC-015475, TC-015475 (step 2), TC-015476, TC-015477, TC-015478, TC-015482, TC-015483, TC-015484, TC-015497, TC-015498, TC-015500, TC-015501, TC-015502, TC-015506, TC-015507, TC-015508, TC-015509, TC-015510, TC-015512, TC-015513, TC-015514, TC-015518, TC-015519, TC-015520, TC-015545, TC-015546, TC-015548, TC-015549, TC-015550, TC-015554, TC-015555, TC-015556</td></tr></tbody></table>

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

**52 test cases · 52 test data files** (52 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 37 · `requires_review` 52<br>**Example:** **TC-015302**<br>**Test case IDs:** TC-015302..TC-015304, TC-015313..TC-015315, TC-015325..TC-015327, TC-015336..TC-015338, TC-015365..TC-015367, TC-015399..TC-015401, TC-015431..TC-015433, TC-015463..TC-015465, TC-015473, TC-015477, TC-015480, TC-015483, TC-015486, TC-015489, TC-015492, TC-015495, TC-015498, TC-015501, TC-015504, TC-015507, TC-015510, TC-015513, TC-015516, TC-015519, TC-015522, TC-015525, TC-015528, TC-015531, TC-015534, TC-015537, TC-015540, TC-015543, TC-015546, TC-015549, TC-015552, TC-015555<br>

<details><summary>All 52 test cases (ID - name)</summary>

• **TC-015302** (BR52_TS1_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015303 (BR52_TS1_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015304 (BR52_TS1_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015313 (BR52_TS2_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015314 (BR52_TS2_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015315 (BR52_TS2_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015325 (BR52_TS3_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015326 (BR52_TS3_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015327 (BR52_TS3_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015336 (BR52_TS4_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015337 (BR52_TS4_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015338 (BR52_TS4_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015365 (BR52_TS5_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015366 (BR52_TS5_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015367 (BR52_TS5_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015399 (BR52_TS6_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015400 (BR52_TS6_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015401 (BR52_TS6_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015431 (BR52_TS7_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015432 (BR52_TS7_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015433 (BR52_TS7_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015463 (BR52_TS8_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015464 (BR52_TS8_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015465 (BR52_TS8_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015473 (BR52_TS9_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015477 (BR52_TS10_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015480 (BR52_TS11_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015483 (BR52_TS12_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015486 (BR52_TS13_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015489 (BR52_TS14_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015492 (BR52_TS15_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015495 (BR52_TS16_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015498 (BR52_TS17_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-015501 (BR52_TS18_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015504 (BR52_TS19_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015507 (BR52_TS20_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015510 (BR52_TS21_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-015513 (BR52_TS22_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015516 (BR52_TS23_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015519 (BR52_TS24_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015522 (BR52_TS25_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-015525 (BR52_TS26_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015528 (BR52_TS27_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015531 (BR52_TS28_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015534 (BR52_TS29_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-015537 (BR52_TS30_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015540 (BR52_TS31_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015543 (BR52_TS32_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015546 (BR52_TS33_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-015549 (BR52_TS34_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015552 (BR52_TS35_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015555 (BR52_TS36_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-015302** (BR52_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015302.step1.purchase.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015302.step1.purchase.json>))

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
      "AccountNumber": "990381327148725031182637",
      "CardDiscretionaryBlockData": "404024743303933827521033950425869171076111500918896",
      "EncryptedPINBlockData": "DA57014551066CF4B1D86C6483F10ACCB1ED",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "153021",
      "ApprovalNumber": "5EPWQE",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-015302.step2.reversal.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015302.step2.reversal.json>))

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
      "AccountNumber": "990381327148725031182637",
      "CardDiscretionaryBlockData": "404024743303933827521033950425869171076111500918896",
      "EncryptedPINBlockData": "8F0959565D6145F5CE160F58C313EBE07BFC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "153021",
      "ApprovalNumber": "YJA6WS",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-015302.step3.totals.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015302.step3.totals.json>))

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
      "HardwareVersion": "IWOUHST7",
      "SoftwareVersion": "14XE2ZFU",
      "FirmwareVersion": "6UYPT238",
      "SequenceNumber": "153022",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-015302.step3.totals.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015302.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 52 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>52</td><td>TC-015302 (step 3), TC-015303 (step 3), TC-015304 (step 2), TC-015313 (step 3), TC-015314 (step 3), TC-015315 (step 2), TC-015325 (step 3), TC-015326 (step 3), TC-015327 (step 2), TC-015336 (step 3), TC-015337 (step 3), TC-015338 (step 2), TC-015365 (step 3), TC-015366 (step 3), TC-015367 (step 2), TC-015399 (step 3), TC-015400 (step 3), TC-015401 (step 2), TC-015431 (step 3), TC-015432 (step 3), TC-015433 (step 2), TC-015463 (step 3), TC-015464 (step 3), TC-015465 (step 2), TC-015473 (step 2), TC-015477 (step 2), TC-015480 (step 2), TC-015483 (step 2), TC-015486 (step 2), TC-015489 (step 2), TC-015492 (step 2), TC-015495 (step 2), TC-015498 (step 2), TC-015501 (step 2), TC-015504 (step 2), TC-015507 (step 2), TC-015510 (step 2), TC-015513 (step 2), TC-015516 (step 2), TC-015519 (step 2), TC-015522 (step 2), TC-015525 (step 2), TC-015528 (step 2), TC-015531 (step 2), TC-015534 (step 2), TC-015537 (step 2), TC-015540 (step 2), TC-015543 (step 2), TC-015546 (step 2), TC-015549 (step 2), TC-015552 (step 2), TC-015555 (step 2)</td></tr></tbody></table>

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 19 · `requires_review` 44<br>**Example:** **TC-015295**<br>**Test case IDs:** TC-015295..TC-015304, TC-015306..TC-015315, TC-015317..TC-015339, TC-015374<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-015295** (BR52_TS1_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015296 (BR52_TS1_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015297 (BR52_TS1_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015298 (BR52_TS1_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015299 (BR52_TS1_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015300 (BR52_TS1_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015301 (BR52_TS1_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015302 (BR52_TS1_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015303 (BR52_TS1_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015304 (BR52_TS1_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015306 (BR52_TS2_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015307 (BR52_TS2_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015308 (BR52_TS2_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015309 (BR52_TS2_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015310 (BR52_TS2_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015311 (BR52_TS2_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015312 (BR52_TS2_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015313 (BR52_TS2_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015314 (BR52_TS2_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015315 (BR52_TS2_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015317 (BR52_TS2_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015318 (BR52_TS3_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015319 (BR52_TS3_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015320 (BR52_TS3_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015321 (BR52_TS3_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015322 (BR52_TS3_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015323 (BR52_TS3_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015324 (BR52_TS3_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015325 (BR52_TS3_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015326 (BR52_TS3_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015327 (BR52_TS3_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015328 (BR52_TS3_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015329 (BR52_TS4_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015330 (BR52_TS4_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015331 (BR52_TS4_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015332 (BR52_TS4_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015333 (BR52_TS4_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015334 (BR52_TS4_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015335 (BR52_TS4_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015336 (BR52_TS4_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015337 (BR52_TS4_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015338 (BR52_TS4_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015339 (BR52_TS4_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015374 (BR52_TS5_TC27) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-015295** (BR52_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015295.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015295.json>))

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
      "AccountNumber": "651254315941468758986604",
      "CardDiscretionaryBlockData": "117137469903445177939900723864209561521883388368720",
      "EncryptedPINBlockData": "F7E232C4EE2763575E61929A85F86ADEED7C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "152951",
      "ApprovalNumber": "91EHG6",  // ❌ ACTUAL "91EHG6" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `91EHG6` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-015295.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015295.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3S6I0E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015310</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3V2SR4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015299</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4737UZ</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-015318, TC-015319, TC-015328</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4FJ5TO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015297</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5CCXPV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015313</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5EPWQE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015302</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5HZJ0V</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-015306, TC-015307, TC-015317</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6KNDRI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015311</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7CDD3P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015324</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7FV3NN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015301</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>87YVY1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015338</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8ILFFP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015337</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>91EHG6</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-015295, TC-015296</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9CAW6R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015304</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9IJEOD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015326</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9VAZXN</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-015329, TC-015330, TC-015339</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A2UZGN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015321</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CTL85G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015336</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D94055</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015334</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E00VZB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015332</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EHDHNY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015310 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FKWVFC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015309</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FTLL7X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015303</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GRJM44</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015315</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GZA54C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015331</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HKA8VK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015314</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MEEO7K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015320</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N2M6ZE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015312</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N9O076</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015327</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PEGK6R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015322</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q3VTFX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015322 (step 3)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SVM411</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015333</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UDCC7Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015323</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UOXQ9H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015333 (step 3)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V5IKWX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015308</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V8XLBO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015299 (step 3)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VUFVSH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015300</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WUH738</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015325</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XA2U4W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015298</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YGM038</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015374</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YQNWP0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015335</td></tr></tbody></table>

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-015366**<br>**Test case IDs:** TC-015366, TC-015400, TC-015432, TC-015464, TC-015486, TC-015489, TC-015492, TC-015495<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-015366** (BR52_TS5_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015400 (BR52_TS6_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015432 (BR52_TS7_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015464 (BR52_TS8_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015486 (BR52_TS13_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015489 (BR52_TS14_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015492 (BR52_TS15_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015495 (BR52_TS16_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-015366** (BR52_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015366.step1.auth-only.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015366.step1.auth-only.json>))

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
      "AccountNumber": "849659804543673327427489",
      "CardDiscretionaryBlockData": "162260634224032273433799174270745919583457483641830",
      "EncryptedPINBlockData": "EB59C8434E6CAF88708B877FBF146D9F8A59",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "153661",
      "ApprovalNumber": "CP2JCS",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-015366.step2.completion.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015366.step2.completion.json>))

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
      "AccountNumber": "849659804543673327427489",
      "CardDiscretionaryBlockData": "162260634224032273433799174270745919583457483641830",
      "EncryptedPINBlockData": "5EECC4F4CA2A6430DD863A7CD6640805B82A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "153661",
      "ApprovalNumber": "FIWVN2",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-015366.step3.totals.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015366.step3.totals.json>))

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
      "HardwareVersion": "U8YSX9KQ",
      "SoftwareVersion": "FAIDA64M",
      "FirmwareVersion": "BXY34KWM",
      "SequenceNumber": "153662",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "1964",  // ❌ ACTUAL "1964" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `1964` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '1964' is not a Card Label code<br><br>**Check by hand:** [TD-TC-015366.step3.totals.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015366.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0100</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015464 (step 3)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1039</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015432 (step 3)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1263</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015489 (step 2)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1964</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015366 (step 3)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2683</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015486 (step 2)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4138</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015492 (step 2)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6142</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015400 (step 3)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6656</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-015495 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-015373**<br>**Test case IDs:** TC-015373, TC-015407, TC-015439, TC-015471<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-015373** (BR52_TS5_TC26) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-015407 (BR52_TS6_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015439 (BR52_TS7_TC25) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015471 (BR52_TS8_TC26) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-015373** (BR52_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015373.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015373.json>))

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
      "AccountNumber": "524862596379822778340884",
      "CardDiscretionaryBlockData": "887533507744583785849552062950473933022742609185314",
      "EncryptedPINBlockData": "BBDF2811DE396C32045B370DDEE82F43A862",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "153731",
      "ApprovalNumber": "YGM038",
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
          "VariableInformation": "5356"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-015373.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015373.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-015373, TC-015407, TC-015439, TC-015471</td></tr></tbody></table>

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

**189 test cases · 214 test data files** (155 positive / 34 negative)<br>**DEV status of these test cases:** `pending_sme` 189 · `needs_client_input` 130 · `requires_review` 189<br>**Example:** **TC-015340**<br>**Test case IDs:** TC-015297, TC-015302, TC-015308, TC-015313, TC-015320, TC-015325, TC-015331, TC-015336, TC-015340, TC-015342..TC-015344, TC-015346..TC-015347, TC-015351..TC-015367, TC-015369, TC-015371, TC-015373..TC-015377, TC-015379..TC-015381, TC-015383..TC-015384, TC-015388..TC-015401, TC-015403..TC-015405, TC-015407..TC-015408, TC-015410..TC-015412, TC-015414..TC-015415, TC-015419..TC-015433, TC-015435..TC-015437, TC-015439..TC-015440, TC-015442..TC-015444, TC-015446..TC-015447, TC-015451..TC-015465, TC-015467..TC-015469, TC-015471..TC-015473, TC-015475..TC-015486, TC-015488..TC-015498, TC-015500..TC-015510, TC-015512..TC-015522, TC-015524..TC-015534, TC-015536..TC-015546, TC-015548..TC-015556<br>

<details><summary>All 189 test cases (ID - name)</summary>

• TC-015297 (BR52_TS1_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015302 (BR52_TS1_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015308 (BR52_TS2_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015313 (BR52_TS2_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015320 (BR52_TS3_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015325 (BR52_TS3_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015331 (BR52_TS4_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015336 (BR52_TS4_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-015340** (BR52_TS5_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015342 (BR52_TS5_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015343 (BR52_TS5_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-015344 (BR52_TS5_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-015346 (BR52_TS5_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-015347 (BR52_TS5_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-015351 (BR52_TS5_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015352 (BR52_TS5_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-015353 (BR52_TS5_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-015354 (BR52_TS5_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-015355 (BR52_TS5_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-015356 (BR52_TS5_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015357 (BR52_TS5_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015358 (BR52_TS5_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015359 (BR52_TS5_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015360 (BR52_TS5_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015361 (BR52_TS5_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015362 (BR52_TS5_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015363 (BR52_TS5_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-015364 (BR52_TS5_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015365 (BR52_TS5_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015366 (BR52_TS5_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015367 (BR52_TS5_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015369 (BR52_TS5_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015371 (BR52_TS5_TC25) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-015373 (BR52_TS5_TC26) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-015374 (BR52_TS5_TC27) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015375 (BR52_TS5_TC28) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015376 (BR52_TS5_TC29) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015377 (BR52_TS6_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015379 (BR52_TS6_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015380 (BR52_TS6_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015381 (BR52_TS6_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-015383 (BR52_TS6_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015384 (BR52_TS6_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-015388 (BR52_TS6_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-015389 (BR52_TS6_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-015390 (BR52_TS6_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-015391 (BR52_TS6_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015392 (BR52_TS6_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015393 (BR52_TS6_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015394 (BR52_TS6_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015395 (BR52_TS6_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015396 (BR52_TS6_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015397 (BR52_TS6_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-015398 (BR52_TS6_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015399 (BR52_TS6_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015400 (BR52_TS6_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015401 (BR52_TS6_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015403 (BR52_TS6_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015404 (BR52_TS6_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015405 (BR52_TS6_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015407 (BR52_TS6_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015408 (BR52_TS7_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015410 (BR52_TS7_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015411 (BR52_TS7_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015412 (BR52_TS7_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-015414 (BR52_TS7_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015415 (BR52_TS7_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-015419 (BR52_TS7_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-015420 (BR52_TS7_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-015421 (BR52_TS7_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-015422 (BR52_TS7_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-015423 (BR52_TS7_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015424 (BR52_TS7_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015425 (BR52_TS7_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015426 (BR52_TS7_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015427 (BR52_TS7_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015428 (BR52_TS7_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015429 (BR52_TS7_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-015430 (BR52_TS7_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015431 (BR52_TS7_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015432 (BR52_TS7_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015433 (BR52_TS7_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015435 (BR52_TS7_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015436 (BR52_TS7_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015437 (BR52_TS7_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015439 (BR52_TS7_TC25) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015440 (BR52_TS8_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015442 (BR52_TS8_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015443 (BR52_TS8_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015444 (BR52_TS8_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-015446 (BR52_TS8_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015447 (BR52_TS8_TC7) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-015451 (BR52_TS8_TC8) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-015452 (BR52_TS8_TC9) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-015453 (BR52_TS8_TC10) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-015454 (BR52_TS8_TC11) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015455 (BR52_TS8_TC12) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015456 (BR52_TS8_TC13) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015457 (BR52_TS8_TC14) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015458 (BR52_TS8_TC15) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015459 (BR52_TS8_TC16) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015460 (BR52_TS8_TC17) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015461 (BR52_TS8_TC18) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-015462 (BR52_TS8_TC19) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015463 (BR52_TS8_TC20) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015464 (BR52_TS8_TC21) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015465 (BR52_TS8_TC22) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015467 (BR52_TS8_TC23) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015468 (BR52_TS8_TC24) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015469 (BR52_TS8_TC25) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015471 (BR52_TS8_TC26) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015472 (BR52_TS9_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-015473 (BR52_TS9_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015475 (BR52_TS9_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-015476 (BR52_TS10_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015477 (BR52_TS10_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015478 (BR52_TS10_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015479 (BR52_TS11_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015480 (BR52_TS11_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015481 (BR52_TS11_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015482 (BR52_TS12_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015483 (BR52_TS12_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015484 (BR52_TS12_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015485 (BR52_TS13_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-015486 (BR52_TS13_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015488 (BR52_TS14_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-015489 (BR52_TS14_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015490 (BR52_TS14_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015491 (BR52_TS15_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-015492 (BR52_TS15_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015493 (BR52_TS15_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015494 (BR52_TS16_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-015495 (BR52_TS16_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015496 (BR52_TS16_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015497 (BR52_TS17_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-015498 (BR52_TS17_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-015500 (BR52_TS18_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-015501 (BR52_TS18_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015502 (BR52_TS18_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015503 (BR52_TS19_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-015504 (BR52_TS19_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015505 (BR52_TS19_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015506 (BR52_TS20_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-015507 (BR52_TS20_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015508 (BR52_TS20_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015509 (BR52_TS21_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-015510 (BR52_TS21_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-015512 (BR52_TS22_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-015513 (BR52_TS22_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015514 (BR52_TS22_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015515 (BR52_TS23_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-015516 (BR52_TS23_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015517 (BR52_TS23_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015518 (BR52_TS24_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-015519 (BR52_TS24_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015520 (BR52_TS24_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015521 (BR52_TS25_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-015522 (BR52_TS25_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-015524 (BR52_TS26_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-015525 (BR52_TS26_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015526 (BR52_TS26_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-015527 (BR52_TS27_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-015528 (BR52_TS27_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015529 (BR52_TS27_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-015530 (BR52_TS28_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-015531 (BR52_TS28_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015532 (BR52_TS28_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-015533 (BR52_TS29_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-015534 (BR52_TS29_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-015536 (BR52_TS30_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-015537 (BR52_TS30_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015538 (BR52_TS30_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-015539 (BR52_TS31_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-015540 (BR52_TS31_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015541 (BR52_TS31_TC4) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-015542 (BR52_TS32_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-015543 (BR52_TS32_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015544 (BR52_TS32_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-015545 (BR52_TS33_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-015546 (BR52_TS33_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-015548 (BR52_TS34_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-015549 (BR52_TS34_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015550 (BR52_TS34_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015551 (BR52_TS35_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-015552 (BR52_TS35_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015553 (BR52_TS35_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015554 (BR52_TS36_TC1) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-015555 (BR52_TS36_TC2) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015556 (BR52_TS36_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-015340** (BR52_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015340.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015340.json>))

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
      "AccountNumber": "524862596379822778340884",
      "CardDiscretionaryBlockData": "887533507744583785849552062950473933022742609185314",
      "EncryptedPINBlockData": "BBDF2811DE396C32045B370DDEE82F43A862",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "153401",
      "ApprovalNumber": "YGM038",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-015340.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015340.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 214 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>214</td><td>TC-015297 (step 2), TC-015302 (step 2), TC-015308 (step 2), TC-015313 (step 2), TC-015320 (step 2), TC-015325 (step 2), TC-015331 (step 2), TC-015336 (step 2), TC-015340, TC-015342, TC-015343, TC-015344, TC-015346, TC-015347, TC-015351, TC-015352, TC-015353, TC-015354, TC-015355, TC-015356, TC-015357, TC-015357 (step 2), TC-015358, TC-015359, TC-015359 (step 3), TC-015360, TC-015361, TC-015362, TC-015363, TC-015363 (step 2), TC-015364, TC-015364 (step 2), TC-015364 (step 3), TC-015365, TC-015365 (step 2), TC-015366, TC-015367, TC-015369, TC-015371, TC-015373, TC-015374, TC-015375, TC-015376, TC-015377, TC-015379, TC-015380, TC-015381, TC-015383, TC-015384, TC-015388, TC-015389, TC-015390, TC-015391, TC-015391 (step 2), TC-015392, TC-015393, TC-015393 (step 3), TC-015394, TC-015395, TC-015396, TC-015397, TC-015397 (step 2), TC-015398, TC-015398 (step 2), TC-015398 (step 3), TC-015399, TC-015399 (step 2), TC-015400, TC-015401, TC-015403, TC-015404, TC-015405, TC-015407, TC-015408, TC-015410, TC-015411, TC-015412, TC-015414, TC-015415, TC-015419, TC-015420, TC-015421, TC-015422, TC-015423, TC-015423 (step 2), TC-015424, TC-015425, TC-015425 (step 3), TC-015426, TC-015427, TC-015428, TC-015429, TC-015429 (step 2), TC-015430, TC-015430 (step 2), TC-015430 (step 3), TC-015431, TC-015431 (step 2), TC-015432, TC-015433, TC-015435, TC-015436, TC-015437, TC-015439, TC-015440, TC-015442, TC-015443, TC-015444, TC-015446, TC-015447, TC-015451, TC-015452, TC-015453, TC-015454, TC-015455, TC-015455 (step 2), TC-015456, TC-015457, TC-015457 (step 3), TC-015458, TC-015459, TC-015460, TC-015461, TC-015461 (step 2), TC-015462, TC-015462 (step 2), TC-015462 (step 3), TC-015463, TC-015463 (step 2), TC-015464, TC-015465, TC-015467, TC-015468, TC-015469, TC-015471, TC-015472, TC-015473, TC-015475, TC-015475 (step 2), TC-015476, TC-015477, TC-015478, TC-015479, TC-015480, TC-015481, TC-015482, TC-015483, TC-015484, TC-015485, TC-015486, TC-015488, TC-015489, TC-015490, TC-015491, TC-015492, TC-015493, TC-015494, TC-015495, TC-015496, TC-015497, TC-015498, TC-015500, TC-015501, TC-015502, TC-015503, TC-015504, TC-015505, TC-015506, TC-015507, TC-015508, TC-015509, TC-015510, TC-015512, TC-015513, TC-015514, TC-015515, TC-015516, TC-015517, TC-015518, TC-015519, TC-015520, TC-015521, TC-015522, TC-015524, TC-015525, TC-015526, TC-015527, TC-015528, TC-015529, TC-015530, TC-015531, TC-015532, TC-015533, TC-015534, TC-015536, TC-015537, TC-015538, TC-015539, TC-015540, TC-015541, TC-015542, TC-015543, TC-015544, TC-015545, TC-015546, TC-015548, TC-015549, TC-015550, TC-015551, TC-015552, TC-015553, TC-015554, TC-015555, TC-015556</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-015346**<br>**Test case IDs:** TC-015346, TC-015383, TC-015414, TC-015446<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-015346** (BR52_TS5_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-015383 (BR52_TS6_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015414 (BR52_TS7_TC5) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015446 (BR52_TS8_TC6) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-015346** (BR52_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015346.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015346.json>))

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
      "AccountNumber": "524862596379822778340884",
      "CardDiscretionaryBlockData": "887533507744583785849552062950473933022742609185314",
      "EncryptedPINBlockData": "BBDF2811DE396C32045B370DDEE82F43A862",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "153461",
      "ApprovalNumber": "YGM038",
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
          "VariableInformation": "30673423"  // ❌ ACTUAL "30673423" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `30673423` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '30673423' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-015346.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015346.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>11879523</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015446</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>28458676</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015383</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>30673423</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015346</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>94528137</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015414</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-015475**<br>**Test case IDs:** TC-015475<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-015475** (BR52_TS9_TC3) - BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-015475** (BR52_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-015475.step1.return.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015475.step1.return.json>))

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
      "AccountNumber": "854831614785541813076609",
      "CardDiscretionaryBlockData": "662800001140235552193385164964757355160292470849772",
      "EncryptedPINBlockData": "2F59406A1C1B8CC73AA6EA3A0D4B1F6A57E8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "154751",
      "ApprovalNumber": "LW9QHW",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-015475.step2.void-return.json](<../../../Full-run-11_Dec/paypoint_stored_value/test_data/TD-TC-015475.step2.void-return.json>))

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
      "AccountNumber": "854831614785541813076609",
      "CardDiscretionaryBlockData": "662800001140235552193385164964757355160292470849772",
      "EncryptedPINBlockData": "A56E4FC732184ADDEB5BE2F3EE0C6FB4CBAC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "154751",
      "ApprovalNumber": "B4LBJS",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/paypoint_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-015475 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233120Z` · 2026-12-12 23:34 UTC
