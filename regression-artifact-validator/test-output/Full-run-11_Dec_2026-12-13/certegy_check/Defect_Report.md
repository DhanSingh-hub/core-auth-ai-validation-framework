# Full-run-11_Dec - certegy_check (BR12 BUYPASS ATL105 Certegy Check): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/certegy_check](<../../../Full-run-11_Dec/certegy_check>) - BR `certegy_check` (BR12 BUYPASS ATL105 Certegy Check, build `full-atl105-cabb3d4227`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

107 TCs (92 positive / 15 negative; 32 multi-step) · 143 test data files · 60 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 107; **status_reasons:** `pending_sme` 107 · `needs_client_input` 70 · `requires_review` 106 (of 107 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 105 of these test cases (status_reasons: `pending_sme` 105 · `needs_client_input` 69 · `requires_review` 105).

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

Rules on 100%: 143/143 test data files and 107/107 test cases evaluated by 112 rules; AI review: 15/15 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**6 defects** (6 test data · 0 test design · 0 BR / scenario) in 105 test cases and 141 test data files; High 4 · Medium 2 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>105</td><td>129</td></tr>
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>66</td><td>66</td></tr>
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>4</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>5</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>39</td><td>39</td></tr>
<tr><td>6</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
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

**105 test cases · 129 test data files** (92 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 69 · `requires_review` 105<br>**Example:** **TC-005312**<br>**Test case IDs:** TC-005312, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420..TC-005452<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-005312** (BR12_TS1_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005314 (BR12_TS1_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005315 (BR12_TS1_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005316 (BR12_TS1_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005318 (BR12_TS1_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005319 (BR12_TS1_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005324 (BR12_TS1_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005325 (BR12_TS1_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005326 (BR12_TS1_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005327 (BR12_TS1_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005328 (BR12_TS1_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-005329 (BR12_TS1_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005330 (BR12_TS1_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-005331 (BR12_TS1_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005332 (BR12_TS1_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005335 (BR12_TS1_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-005336 (BR12_TS1_TC17) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005338 (BR12_TS1_TC18) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005339 (BR12_TS1_TC19) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005340 (BR12_TS1_TC20) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005341 (BR12_TS1_TC21) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005342 (BR12_TS1_TC22) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005343 (BR12_TS1_TC23) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-005344 (BR12_TS1_TC24) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005345 (BR12_TS1_TC25) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005346 (BR12_TS1_TC26) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-005347 (BR12_TS2_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005349 (BR12_TS2_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005350 (BR12_TS2_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005351 (BR12_TS2_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005353 (BR12_TS2_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005354 (BR12_TS2_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005359 (BR12_TS2_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005360 (BR12_TS2_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005361 (BR12_TS2_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005362 (BR12_TS2_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005363 (BR12_TS2_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005364 (BR12_TS2_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005367 (BR12_TS2_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005368 (BR12_TS2_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005370 (BR12_TS2_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005371 (BR12_TS3_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005373 (BR12_TS3_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005374 (BR12_TS3_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005375 (BR12_TS3_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005377 (BR12_TS3_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005378 (BR12_TS3_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005383 (BR12_TS3_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005384 (BR12_TS3_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005385 (BR12_TS3_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005386 (BR12_TS3_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005387 (BR12_TS3_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005388 (BR12_TS3_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005389 (BR12_TS3_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005392 (BR12_TS3_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005393 (BR12_TS3_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005395 (BR12_TS3_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005396 (BR12_TS4_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005398 (BR12_TS4_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005399 (BR12_TS4_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005400 (BR12_TS4_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005402 (BR12_TS4_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005403 (BR12_TS4_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005408 (BR12_TS4_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005409 (BR12_TS4_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005410 (BR12_TS4_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005411 (BR12_TS4_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005412 (BR12_TS4_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-005413 (BR12_TS4_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005414 (BR12_TS4_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005417 (BR12_TS4_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005418 (BR12_TS4_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005420 (BR12_TS4_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005421 (BR12_TS5_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005422 (BR12_TS5_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005423 (BR12_TS5_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005424 (BR12_TS5_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005425 (BR12_TS5_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005426 (BR12_TS5_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005427 (BR12_TS5_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005428 (BR12_TS5_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined<br>• TC-005429 (BR12_TS6_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005430 (BR12_TS6_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005431 (BR12_TS6_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005432 (BR12_TS6_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005433 (BR12_TS6_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005434 (BR12_TS6_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005435 (BR12_TS6_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005436 (BR12_TS6_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005437 (BR12_TS7_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005438 (BR12_TS7_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005439 (BR12_TS7_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005440 (BR12_TS7_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005443 (BR12_TS7_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005444 (BR12_TS7_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005445 (BR12_TS8_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005446 (BR12_TS8_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005447 (BR12_TS8_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005448 (BR12_TS8_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005449 (BR12_TS8_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005450 (BR12_TS8_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005451 (BR12_TS8_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005452 (BR12_TS8_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-005312** (BR12_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005312.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",  // ❌ ACTUAL "122" → ✅ EXPECTED: 140  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "356066371990510800849493",
      "CardDiscretionaryBlockData": "RI072760",
      "EncryptedPINBlockData": "3326C485B50F857D3681DBD127A44BBEEDF8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053121",
      "ApprovalNumber": "TH3CJE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T947786221A297608833019943615C353730",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0071231318",
      "CustomerLastName": "NOIUFU95W29HI0KVWQAZZI99",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `122` ❌<br>• **Expected** = 140 ✅<br>• **Corrected value** = `140`<br>• **Note**: fields+separators=140; field data only=123<br><br>**Check by hand:** [TD-TC-005312.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 129 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-005331 (step 2), TC-005363 (step 2), TC-005388 (step 2), TC-005413 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>4</td><td>TC-005392, TC-005443, TC-005443 (step 2), TC-005444</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>122</code></td><td>140</td><td>106</td><td>TC-005312, TC-005314, TC-005315, TC-005316, TC-005318, TC-005319, TC-005324, TC-005325, TC-005326, TC-005327, TC-005328, TC-005329, TC-005330, TC-005331, TC-005332, TC-005336, TC-005338, TC-005339, TC-005340, TC-005341, TC-005345, TC-005346, TC-005347, TC-005349, TC-005350, TC-005351, TC-005353, TC-005354, TC-005359, TC-005360, TC-005361, TC-005362, TC-005363, TC-005364, TC-005368, TC-005370, TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005386, TC-005387, TC-005388, TC-005389, TC-005393, TC-005395, TC-005396, TC-005398, TC-005399, TC-005400, TC-005402, TC-005403, TC-005408, TC-005409, TC-005410, TC-005411, TC-005412, TC-005413, TC-005414, TC-005418, TC-005420, TC-005421, TC-005422, TC-005422 (step 2), TC-005423, TC-005423 (step 2), TC-005424, TC-005424 (step 2), TC-005425, TC-005425 (step 2), TC-005426, TC-005429, TC-005430, TC-005430 (step 2), TC-005431, TC-005431 (step 2), TC-005432, TC-005432 (step 2), TC-005433, TC-005433 (step 2), TC-005434, TC-005437, TC-005438, TC-005438 (step 2), TC-005439, TC-005439 (step 2), TC-005440, TC-005440 (step 2), TC-005441, TC-005441 (step 2), TC-005442, TC-005445, TC-005446, TC-005446 (step 2), TC-005447, TC-005447 (step 2), TC-005448, TC-005448 (step 2), TC-005449, TC-005449 (step 2), TC-005450</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>15</td><td>TC-005335, TC-005342, TC-005343, TC-005344, TC-005367, TC-005417, TC-005427, TC-005427 (step 2), TC-005428, TC-005435, TC-005435 (step 2), TC-005436, TC-005451, TC-005451 (step 2), TC-005452</td></tr></tbody></table>

</details>

---

## Defect 2: Approval Number sent on an original purchase request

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

**66 test cases · 66 test data files** (61 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 66 · `needs_client_input` 49 · `requires_review` 66<br>**Example:** **TC-005312**<br>**Test case IDs:** TC-005312, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005339, TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420<br>

<details><summary>All 66 test cases (ID - name)</summary>

• **TC-005312** (BR12_TS1_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005314 (BR12_TS1_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005315 (BR12_TS1_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005316 (BR12_TS1_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005318 (BR12_TS1_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005319 (BR12_TS1_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005324 (BR12_TS1_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005325 (BR12_TS1_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005326 (BR12_TS1_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005327 (BR12_TS1_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005328 (BR12_TS1_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-005329 (BR12_TS1_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005330 (BR12_TS1_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-005331 (BR12_TS1_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005332 (BR12_TS1_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005335 (BR12_TS1_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-005336 (BR12_TS1_TC17) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005338 (BR12_TS1_TC18) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005339 (BR12_TS1_TC19) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005347 (BR12_TS2_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005349 (BR12_TS2_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005350 (BR12_TS2_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005351 (BR12_TS2_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005353 (BR12_TS2_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005354 (BR12_TS2_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005359 (BR12_TS2_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005360 (BR12_TS2_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005361 (BR12_TS2_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005362 (BR12_TS2_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005363 (BR12_TS2_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005364 (BR12_TS2_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005367 (BR12_TS2_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005368 (BR12_TS2_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005370 (BR12_TS2_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005371 (BR12_TS3_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005373 (BR12_TS3_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005374 (BR12_TS3_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005375 (BR12_TS3_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005377 (BR12_TS3_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005378 (BR12_TS3_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005383 (BR12_TS3_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005384 (BR12_TS3_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005385 (BR12_TS3_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005386 (BR12_TS3_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005387 (BR12_TS3_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005388 (BR12_TS3_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005389 (BR12_TS3_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005392 (BR12_TS3_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005393 (BR12_TS3_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005395 (BR12_TS3_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005396 (BR12_TS4_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005398 (BR12_TS4_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005399 (BR12_TS4_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005400 (BR12_TS4_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005402 (BR12_TS4_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005403 (BR12_TS4_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005408 (BR12_TS4_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005409 (BR12_TS4_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005410 (BR12_TS4_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005411 (BR12_TS4_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005412 (BR12_TS4_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-005413 (BR12_TS4_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005414 (BR12_TS4_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005417 (BR12_TS4_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005418 (BR12_TS4_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005420 (BR12_TS4_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-005312** (BR12_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005312.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "356066371990510800849493",
      "CardDiscretionaryBlockData": "RI072760",
      "EncryptedPINBlockData": "3326C485B50F857D3681DBD127A44BBEEDF8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053121",
      "ApprovalNumber": "TH3CJE",  // ❌ ACTUAL "TH3CJE" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T947786221A297608833019943615C353730",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0071231318",
      "CustomerLastName": "NOIUFU95W29HI0KVWQAZZI99",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `TH3CJE` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-005312.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 66 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1YLZZL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005413</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3HYGV5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005414</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>49ZI9K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005331</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8MVBSZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005363</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8V1FFE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005388</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I6XFKS</code></td><td>(not populated on an original Purchase request)</td><td>13</td><td>TC-005347, TC-005349, TC-005350, TC-005351, TC-005353, TC-005354, TC-005359, TC-005360, TC-005361, TC-005362, TC-005367, TC-005368, TC-005370</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IHPF9R</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-005396, TC-005398, TC-005399, TC-005400, TC-005402, TC-005403, TC-005408, TC-005409, TC-005410, TC-005411, TC-005412, TC-005417, TC-005418, TC-005420</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IUXXXV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005332</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NA7JPJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005364</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q60CTQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-005389</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RX4F1Z</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005386, TC-005387, TC-005392, TC-005393, TC-005395</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TH3CJE</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-005312, TC-005314, TC-005315, TC-005316, TC-005318, TC-005319, TC-005324, TC-005325, TC-005326, TC-005327, TC-005328, TC-005329, TC-005330, TC-005335, TC-005336, TC-005338, TC-005339</td></tr></tbody></table>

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 6 · `requires_review` 12<br>**Example:** **TC-005332**<br>**Test case IDs:** TC-005332, TC-005364, TC-005389, TC-005414, TC-005425..TC-005426, TC-005433..TC-005434, TC-005441..TC-005442, TC-005449..TC-005450<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-005332** (BR12_TS1_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005364 (BR12_TS2_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005389 (BR12_TS3_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005414 (BR12_TS4_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005425 (BR12_TS5_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005426 (BR12_TS5_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005433 (BR12_TS6_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005434 (BR12_TS6_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005449 (BR12_TS8_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005450 (BR12_TS8_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-005332** (BR12_TS1_TC15) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005332.step1.purchase.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005332.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "578373093371214376859023",
      "CardDiscretionaryBlockData": "NC042383",
      "EncryptedPINBlockData": "BB0F7E1582C53BD5BAC2512A8BD0982F8932",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053321",
      "ApprovalNumber": "IUXXXV",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T962491083A803437565891115433C414183",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6412382405",
      "CustomerLastName": "DBZM043SA2BK2YBHHZB5MZCF",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

<br>**Step 2 - totals - Totals Request** ([TD-TC-005332.step2.totals.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005332.step2.totals.json>))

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
      "Password": "",  // ❌ ACTUAL "" → ✅ EXPECTED: merchant password: up to 6 digits, right-aligned with spaces to 6  [D-TOT-010]
      "TotalsDate": "111111",
      "HardwareVersion": "4IPO8LMY",
      "SoftwareVersion": "ZD77HECQ",
      "FirmwareVersion": "1EJH29PJ",
      "SequenceNumber": "053322",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "CK  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

**What is wrong:** Step 2 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-005332.step2.totals.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005332.step2.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>12</td><td>TC-005332 (step 2), TC-005364 (step 2), TC-005389 (step 2), TC-005414 (step 2), TC-005425 (step 3), TC-005426 (step 2), TC-005433 (step 3), TC-005434 (step 2), TC-005441 (step 3), TC-005442 (step 2), TC-005449 (step 3), TC-005450 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 4: Variable Information Length is not the 3-digit length of its Variable Information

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-005338**<br>**Test case IDs:** TC-005338, TC-005370, TC-005395, TC-005420<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005338** (BR12_TS1_TC18) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005370 (BR12_TS2_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005395 (BR12_TS3_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005420 (BR12_TS4_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-005338** (BR12_TS1_TC18) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005338.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005338.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "356066371990510800849493",
      "CardDiscretionaryBlockData": "RI072760",
      "EncryptedPINBlockData": "3326C485B50F857D3681DBD127A44BBEEDF8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053381",
      "ApprovalNumber": "TH3CJE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T947786221A297608833019943615C353730",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0071231318",
      "CustomerLastName": "NOIUFU95W29HI0KVWQAZZI99",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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
          "VariableInformation": "2566"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-005338.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005338.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-005338, TC-005370, TC-005395, TC-005420</td></tr></tbody></table>

</details>

---

## Defect 5: Local Date and Local Time sent on a transaction that does not carry it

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

**39 test cases · 39 test data files** (31 positive / 8 negative)<br>**DEV status of these test cases:** `pending_sme` 39 · `needs_client_input` 20 · `requires_review` 39<br>**Example:** **TC-005421**<br>**Test case IDs:** TC-005339..TC-005342, TC-005344..TC-005346, TC-005421..TC-005452<br>

<details><summary>All 39 test cases (ID - name)</summary>

• TC-005339 (BR12_TS1_TC19) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005340 (BR12_TS1_TC20) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005341 (BR12_TS1_TC21) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005342 (BR12_TS1_TC22) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005344 (BR12_TS1_TC24) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005345 (BR12_TS1_TC25) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005346 (BR12_TS1_TC26) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-005421** (BR12_TS5_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005422 (BR12_TS5_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005423 (BR12_TS5_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005424 (BR12_TS5_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005425 (BR12_TS5_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005426 (BR12_TS5_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005427 (BR12_TS5_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005428 (BR12_TS5_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined<br>• TC-005429 (BR12_TS6_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005430 (BR12_TS6_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005431 (BR12_TS6_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005432 (BR12_TS6_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005433 (BR12_TS6_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005434 (BR12_TS6_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005435 (BR12_TS6_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005436 (BR12_TS6_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005437 (BR12_TS7_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005438 (BR12_TS7_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005439 (BR12_TS7_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005440 (BR12_TS7_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005443 (BR12_TS7_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005444 (BR12_TS7_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005445 (BR12_TS8_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005446 (BR12_TS8_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005447 (BR12_TS8_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005448 (BR12_TS8_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005449 (BR12_TS8_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005450 (BR12_TS8_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005451 (BR12_TS8_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005452 (BR12_TS8_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-005421** (BR12_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-005421.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005421.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "041"
      },
      "AccountNumber": "621525655575996266262854",
      "CardDiscretionaryBlockData": "RI062056",
      "EncryptedPINBlockData": "54D95D1003E4A5229EFCBACCD3AAD7261BF5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054211",
      "ApprovalNumber": "4Z73LN",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T765972164A639583104010767979C154054",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8721987344",
      "CustomerLastName": "4SLCAWRMKY82F8A8N3LON7AG",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-005421.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005421.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 39 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>39</td><td>TC-005339, TC-005340, TC-005341, TC-005342, TC-005344, TC-005345, TC-005346, TC-005421, TC-005422, TC-005423, TC-005424, TC-005425, TC-005426, TC-005427, TC-005428, TC-005429, TC-005430, TC-005431, TC-005432, TC-005433, TC-005434, TC-005435, TC-005436, TC-005437, TC-005438, TC-005439, TC-005440, TC-005441, TC-005442, TC-005443, TC-005444, TC-005445, TC-005446, TC-005447, TC-005448, TC-005449, TC-005450, TC-005451, TC-005452</td></tr></tbody></table>

</details>

---

## Defect 6: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-005318**<br>**Test case IDs:** TC-005318, TC-005353, TC-005377, TC-005402<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005318** (BR12_TS1_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005353 (BR12_TS2_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005377 (BR12_TS3_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005402 (BR12_TS4_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-005318** (BR12_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005318.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005318.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "356066371990510800849493",
      "CardDiscretionaryBlockData": "RI072760",
      "EncryptedPINBlockData": "3326C485B50F857D3681DBD127A44BBEEDF8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053181",
      "ApprovalNumber": "TH3CJE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T947786221A297608833019943615C353730",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0071231318",
      "CustomerLastName": "NOIUFU95W29HI0KVWQAZZI99",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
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
          "VariableInformation": "22734258"  // ❌ ACTUAL "22734258" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `22734258` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '22734258' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-005318.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005318.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>22734258</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005318</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>63434142</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005353</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>64934591</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005402</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>72702491</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005377</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T232810Z` · 2026-12-12 23:33 UTC
