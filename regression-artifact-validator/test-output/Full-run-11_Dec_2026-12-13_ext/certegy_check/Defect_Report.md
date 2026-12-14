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

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 107; **status_reasons:** `pending_sme` 107 · `needs_client_input` 70 · `requires_review` 106 (of 107 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 107 of these test cases (status_reasons: `pending_sme` 107 · `needs_client_input` 70 · `requires_review` 106).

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

Rules on 100%: 143/143 test data files and 107/107 test cases evaluated by 142 rules; AI review: 43/43 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**15 defects** (14 test data · 1 test design · 0 BR / scenario) in 107 test cases and 143 test data files; High 8 · Medium 7 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-PRS-009</code> Check Account Number does not carry the check's MICR data</td><td>Test data defect</td><td>High</td><td>107</td><td>131</td></tr>
<tr><td>2</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>105</td><td>129</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>66</td><td>66</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>5</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>9</td><td>11</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-PRG-015</code> Transaction type not supported for check processing (Purchase only)</td><td>Test design defect</td><td>High</td><td>32</td><td>0</td></tr>
<tr><td>9</td><td><code>D-FLD-009</code> Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format</td><td>Test data defect</td><td>Medium</td><td>104</td><td>128</td></tr>
<tr><td>10</td><td><code>D-PRS-011</code> Manually entered check lacks the driver's license data its check processor requires</td><td>Test data defect</td><td>Medium</td><td>25</td><td>31</td></tr>
<tr><td>11</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>39</td><td>39</td></tr>
<tr><td>12</td><td><code>D-PRS-010</code> Manually keyed check is sent without its Check Number</td><td>Test data defect</td><td>Medium</td><td>25</td><td>31</td></tr>
<tr><td>13</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>14</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>15</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
</tbody>
</table>

---

## Defect 1: Check Account Number does not carry the check's MICR data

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

**107 test cases · 131 test data files** (92 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 107 · `needs_client_input` 70 · `requires_review` 106<br>**Example:** **TC-005312**<br>**Test case IDs:** TC-005312, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420..TC-005454<br>

<details><summary>All 107 test cases (ID - name)</summary>

• **TC-005312** (BR12_TS1_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005314 (BR12_TS1_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005315 (BR12_TS1_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005316 (BR12_TS1_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005318 (BR12_TS1_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005319 (BR12_TS1_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005324 (BR12_TS1_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005325 (BR12_TS1_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005326 (BR12_TS1_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005327 (BR12_TS1_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005328 (BR12_TS1_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-005329 (BR12_TS1_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005330 (BR12_TS1_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-005331 (BR12_TS1_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005332 (BR12_TS1_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005335 (BR12_TS1_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-005336 (BR12_TS1_TC17) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005338 (BR12_TS1_TC18) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005339 (BR12_TS1_TC19) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005340 (BR12_TS1_TC20) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005341 (BR12_TS1_TC21) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005342 (BR12_TS1_TC22) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005343 (BR12_TS1_TC23) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-005344 (BR12_TS1_TC24) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005345 (BR12_TS1_TC25) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005346 (BR12_TS1_TC26) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-005347 (BR12_TS2_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005349 (BR12_TS2_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005350 (BR12_TS2_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005351 (BR12_TS2_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005353 (BR12_TS2_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005354 (BR12_TS2_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005359 (BR12_TS2_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005360 (BR12_TS2_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005361 (BR12_TS2_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005362 (BR12_TS2_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005363 (BR12_TS2_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005364 (BR12_TS2_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005367 (BR12_TS2_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005368 (BR12_TS2_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005370 (BR12_TS2_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005371 (BR12_TS3_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005373 (BR12_TS3_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005374 (BR12_TS3_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005375 (BR12_TS3_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005377 (BR12_TS3_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005378 (BR12_TS3_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005383 (BR12_TS3_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005384 (BR12_TS3_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005385 (BR12_TS3_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005386 (BR12_TS3_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005387 (BR12_TS3_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005388 (BR12_TS3_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005389 (BR12_TS3_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005392 (BR12_TS3_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005393 (BR12_TS3_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005395 (BR12_TS3_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005396 (BR12_TS4_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005398 (BR12_TS4_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005399 (BR12_TS4_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005400 (BR12_TS4_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005402 (BR12_TS4_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005403 (BR12_TS4_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005408 (BR12_TS4_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005409 (BR12_TS4_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005410 (BR12_TS4_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005411 (BR12_TS4_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005412 (BR12_TS4_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-005413 (BR12_TS4_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005414 (BR12_TS4_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005417 (BR12_TS4_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005418 (BR12_TS4_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005420 (BR12_TS4_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005421 (BR12_TS5_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005422 (BR12_TS5_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005423 (BR12_TS5_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005424 (BR12_TS5_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005425 (BR12_TS5_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005426 (BR12_TS5_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005427 (BR12_TS5_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005428 (BR12_TS5_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined<br>• TC-005429 (BR12_TS6_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005430 (BR12_TS6_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005431 (BR12_TS6_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005432 (BR12_TS6_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005433 (BR12_TS6_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005434 (BR12_TS6_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005435 (BR12_TS6_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005436 (BR12_TS6_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005437 (BR12_TS7_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005438 (BR12_TS7_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005439 (BR12_TS7_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005440 (BR12_TS7_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005443 (BR12_TS7_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005444 (BR12_TS7_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005445 (BR12_TS8_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005446 (BR12_TS8_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005447 (BR12_TS8_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005448 (BR12_TS8_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005449 (BR12_TS8_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005450 (BR12_TS8_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005451 (BR12_TS8_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005452 (BR12_TS8_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005453 (BR12_TS7_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005454 (BR12_TS43_TC1) - BUYPASS ATL105 Certegy Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-009` · High

</td>
<td align="left" valign="top">

**In a check transaction the Account Number holds the MICR data (up to 23 bytes) or, where the service requires it, the driver's license number.**<br><br>**Why this is a defect:** 2026-5 states that all MICR data up to 23 bytes is included in Account Number and that MICR Data is also included in Account Number of Segment 100.<br><br>**Effect:** The host verifies the check against a number unrelated to the MICR line, so the check authorization cannot be performed as designed.<br><br>**Fix:** Put the check's MICR data (first 23 bytes) - or the driver's license number where the service requires it - in Account Number.<br><br>**Review:** ❌ confirmed - The check Account Number is a 24-digit number unrelated to the MICR data, while p.366 and p.441 require the MICR data (or the driver's license) in Account Number.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.366 (13-26)**, 13.2 Element 2 Account Number: "All MICR data (scanned or manually entered) up to 23 bytes are included in this field." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=366>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.441 (13-101)**, 13.2 Element 122 MICR Data: "MICR Data is also included in Account Number (Element No. 2) of the Standard Message Data Segment (Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=441>)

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
      "AccountNumber": "356066371990510800849493",  // ❌ ACTUAL "356066371990510800849493" → ✅ EXPECTED: the check's MICR data (first 23 bytes: T947786221A297608833019) or the driver's license number  [D-PRS-009]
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

**What is wrong:** Step 1 **Standard Message Data Segment → AccountNumber**<br>• **Actual** = `356066371990510800849493` ❌<br>• **Expected** = the check's MICR data (first 23 bytes: T947786221A297608833019) or the driver's license number ✅<br>• **Note**: MICR Data of Segment 110: T947786221A297608833019943615C353730<br><br>**Check by hand:** [TD-TC-005312.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>) → `/Financial Transaction Request/Standard Message Data Segment/AccountNumber` → [PDF p.366](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=366>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 131 occurrences of D-PRS-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>009934392652593681513228</code></td><td>the check's MICR data (first 23 bytes: T918639198A576643297734) or the driver's license number</td><td>1</td><td>TC-005426</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>010231448478543924349215</code></td><td>the check's MICR data (first 23 bytes: T355933063A624759914510) or the driver's license number</td><td>1</td><td>TC-005386</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>089835232762102174627667</code></td><td>the check's MICR data (first 23 bytes: T870220068A712723457361) or the driver's license number</td><td>1</td><td>TC-005411</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>098304935605030662918374</code></td><td>the check's MICR data (first 23 bytes: T095479602A840157979700) or the driver's license number</td><td>2</td><td>TC-005427, TC-005427 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>140028839063135701112951</code></td><td>the check's MICR data (first 23 bytes: T107150101A050269493735) or the driver's license number</td><td>1</td><td>TC-005363</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>171518852269947574879799</code></td><td>the check's MICR data (first 23 bytes: T894668958A288540912853) or the driver's license number</td><td>1</td><td>TC-005434</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>176259708173620998975729</code></td><td>the check's MICR data (first 23 bytes: T378216331A480547047742) or the driver's license number</td><td>2</td><td>TC-005443, TC-005443 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>188482894272666397366785</code></td><td>the check's MICR data (first 23 bytes: T559524479A836485504273) or the driver's license number</td><td>1</td><td>TC-005346</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>194501560514041002820983</code></td><td>the check's MICR data (first 23 bytes: T769793373A668434263054) or the driver's license number</td><td>2</td><td>TC-005448, TC-005448 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>198380154626616436739847</code></td><td>the check's MICR data (first 23 bytes: T615211257A190956655267) or the driver's license number</td><td>2</td><td>TC-005433, TC-005433 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>204414791943655328988254</code></td><td>the check's MICR data (first 23 bytes: T646626990A190154100286) or the driver's license number</td><td>2</td><td>TC-005437, TC-005444</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>226883578582469945052236</code></td><td>the check's MICR data (first 23 bytes: T107323416A633633081385) or the driver's license number</td><td>1</td><td>TC-005339</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>232391912468514864882268</code></td><td>the check's MICR data (first 23 bytes: T496178808A796060031692) or the driver's license number</td><td>2</td><td>TC-005425, TC-005425 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>243956268677364901936837</code></td><td>the check's MICR data (first 23 bytes: T477374463A149555790523) or the driver's license number</td><td>2</td><td>TC-005432, TC-005432 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>273008070263399961106912</code></td><td>the check's MICR data (first 23 bytes: T584554165A831921437283) or the driver's license number</td><td>1</td><td>TC-005414</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>278319061991540249021765</code></td><td>the check's MICR data (first 23 bytes: T820212365A855450499548) or the driver's license number</td><td>2</td><td>TC-005439, TC-005439 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>280210287281885741833545</code></td><td>the check's MICR data (first 23 bytes: T016461155A552117865871) or the driver's license number</td><td>1</td><td>TC-005388 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>303349630696156313102577</code></td><td>the check's MICR data (first 23 bytes: T100386900A283959256642) or the driver's license number</td><td>2</td><td>TC-005423, TC-005423 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>320474120920272495051889</code></td><td>the check's MICR data (first 23 bytes: T381611427A734484904779) or the driver's license number</td><td>2</td><td>TC-005446, TC-005446 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>323953039249666250968432</code></td><td>the check's MICR data (first 23 bytes: T016461155A552117865871) or the driver's license number</td><td>1</td><td>TC-005388</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>329590011619281806839897</code></td><td>the check's MICR data (first 23 bytes: T460998956A375119645839) or the driver's license number</td><td>1</td><td>TC-005362</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>333273257422504132371158</code></td><td>the check's MICR data (first 23 bytes: T985840357A422226736624) or the driver's license number</td><td>13</td><td>TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005387, TC-005392, TC-005393, TC-005395</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>343083630850057296841639</code></td><td>the check's MICR data (first 23 bytes: T110035627A497046468726) or the driver's license number</td><td>2</td><td>TC-005429, TC-005436</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>356066371990510800849493</code></td><td>the check's MICR data (first 23 bytes: T947786221A297608833019) or the driver's license number</td><td>15</td><td>TC-005312, TC-005314, TC-005315, TC-005316, TC-005318, TC-005319, TC-005324, TC-005325, TC-005326, TC-005327, TC-005329, TC-005330, TC-005335, TC-005336, TC-005338</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>424896188084746323696577</code></td><td>the check's MICR data (first 23 bytes: T484982530A931365344627) or the driver's license number</td><td>2</td><td>TC-005430, TC-005430 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>435577824979580428699343</code></td><td>the check's MICR data (first 23 bytes: T216080395A598426784897) or the driver's license number</td><td>2</td><td>TC-005424, TC-005424 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>484376331844032488712317</code></td><td>the check's MICR data (first 23 bytes: EAZCENUS7TT14C1KQ96K47Y) or the driver's license number</td><td>1</td><td>TC-005344</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>509398138900556616355398</code></td><td>the check's MICR data (first 23 bytes: EAZCENUS7TT14C1KQ96K47Y) or the driver's license number</td><td>1</td><td>TC-005343</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>512278369832907084856939</code></td><td>the check's MICR data (first 23 bytes: T984033380A708200845526) or the driver's license number</td><td>2</td><td>TC-005422, TC-005422 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>519423877946208274619658</code></td><td>the check's MICR data (first 23 bytes: T107150101A050269493735) or the driver's license number</td><td>1</td><td>TC-005363 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>542407542458388334945651</code></td><td>the check's MICR data (first 23 bytes: T614644462A306448293386) or the driver's license number</td><td>1</td><td>TC-005331</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>544662983703688555860948</code></td><td>the check's MICR data (first 23 bytes: T892396565A501487868477) or the driver's license number</td><td>2</td><td>TC-005438, TC-005438 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>545191367269276213845733</code></td><td>the check's MICR data (first 23 bytes: T265400016A351943817901) or the driver's license number</td><td>1</td><td>TC-005345</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>552079523362874012035771</code></td><td>the check's MICR data (first 23 bytes: T399774208A296370643830) or the driver's license number</td><td>1</td><td>TC-005453</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>578373093371214376859023</code></td><td>the check's MICR data (first 23 bytes: T962491083A803437565891) or the driver's license number</td><td>1</td><td>TC-005332</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>590093279987116340036859</code></td><td>the check's MICR data (first 23 bytes: T784333762A465167765448) or the driver's license number</td><td>2</td><td>TC-005431, TC-005431 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>594003396171845990290998</code></td><td>the check's MICR data (first 23 bytes: T737112975A958297548730) or the driver's license number</td><td>1</td><td>TC-005413 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>612017452238727237381190</code></td><td>the check's MICR data (first 23 bytes: T534667097A210745562026) or the driver's license number</td><td>2</td><td>TC-005449, TC-005449 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>616051738664530647988798</code></td><td>the check's MICR data (first 23 bytes: T382845172A173454525628) or the driver's license number</td><td>1</td><td>TC-005328</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>616687622388115562793724</code></td><td>the check's MICR data (first 23 bytes: T083397736A823814666739) or the driver's license number</td><td>1</td><td>TC-005341</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>621525655575996266262854</code></td><td>the check's MICR data (first 23 bytes: T765972164A639583104010) or the driver's license number</td><td>2</td><td>TC-005421, TC-005428</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>622827366846852704962733</code></td><td>the check's MICR data (first 23 bytes: T269027591A745596888644) or the driver's license number</td><td>1</td><td>TC-005364</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>675805250328597534618521</code></td><td>the check's MICR data (first 23 bytes: T176154746A334609159834) or the driver's license number</td><td>2</td><td>TC-005451, TC-005451 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>692005522735125573415279</code></td><td>the check's MICR data (first 23 bytes: T614644462A306448293386) or the driver's license number</td><td>1</td><td>TC-005331 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>704674904761242488555652</code></td><td>the check's MICR data (first 23 bytes: T347555300A348850330361) or the driver's license number</td><td>1</td><td>TC-005389</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>720851702408083853348545</code></td><td>the check's MICR data (first 23 bytes: T155353183A502323552532) or the driver's license number</td><td>2</td><td>TC-005445, TC-005452</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>771842013989080413151063</code></td><td>the check's MICR data (first 23 bytes: T737112975A958297548730) or the driver's license number</td><td>1</td><td>TC-005413</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>775643097402766881351021</code></td><td>the check's MICR data (first 23 bytes: T324685123A663862123574) or the driver's license number</td><td>12</td><td>TC-005347, TC-005349, TC-005350, TC-005351, TC-005353, TC-005354, TC-005359, TC-005360, TC-005361, TC-005367, TC-005368, TC-005370</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>792189834847418860138008</code></td><td>the check's MICR data (first 23 bytes: T601335674A059128453924) or the driver's license number</td><td>2</td><td>TC-005435, TC-005435 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>812076337909855932068767</code></td><td>the check's MICR data (first 23 bytes: T400514034A764740223795) or the driver's license number</td><td>1</td><td>TC-005450</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>821493568509214961864376</code></td><td>the check's MICR data (first 23 bytes: T024426004A688168218463) or the driver's license number</td><td>13</td><td>TC-005396, TC-005398, TC-005399, TC-005400, TC-005402, TC-005403, TC-005408, TC-005409, TC-005410, TC-005412, TC-005417, TC-005418, TC-005420</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>846324177602764235523029</code></td><td>the check's MICR data (first 23 bytes: T238042357A005864079009) or the driver's license number</td><td>1</td><td>TC-005442</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>905224710147274203874057</code></td><td>the check's MICR data (first 23 bytes: T144865150A190692648708) or the driver's license number</td><td>2</td><td>TC-005447, TC-005447 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>915929166014719956438061</code></td><td>the check's MICR data (first 23 bytes: T346244120A435573461431) or the driver's license number</td><td>2</td><td>TC-005440, TC-005440 (step 2)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>923516454176230298424878</code></td><td>the check's MICR data (first 23 bytes: T284510378A248225288288) or the driver's license number</td><td>1</td><td>TC-005454</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>931841152456512031139669</code></td><td>the check's MICR data (first 23 bytes: EAZCENUS7TT14C1KQ96K47Y) or the driver's license number</td><td>1</td><td>TC-005342</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>953578137170396878605142</code></td><td>the check's MICR data (first 23 bytes: T085258459A649480195587) or the driver's license number</td><td>1</td><td>TC-005340</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>955263440659800095795813</code></td><td>the check's MICR data (first 23 bytes: T749777615A810434884143) or the driver's license number</td><td>2</td><td>TC-005441, TC-005441 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 2: Standard Message Data Segment length does not match its fields and separators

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

## Defect 5: Track 2 data is longer than 37 characters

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

**9 test cases · 11 test data files** (3 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 9 · `needs_client_input` 6 · `requires_review` 9<br>**Example:** **TC-005342**<br>**Test case IDs:** TC-005335, TC-005342..TC-005344, TC-005367, TC-005427..TC-005428, TC-005435..TC-005436<br>

<details><summary>All 9 test cases (ID - name)</summary>

• TC-005335 (BR12_TS1_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• **TC-005342** (BR12_TS1_TC22) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005343 (BR12_TS1_TC23) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-005344 (BR12_TS1_TC24) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005367 (BR12_TS2_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005427 (BR12_TS5_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005428 (BR12_TS5_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined<br>• TC-005435 (BR12_TS6_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005436 (BR12_TS6_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-005342** (BR12_TS1_TC22) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - reversal - Financial Transaction Request** ([TD-TC-005342.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005342.json>))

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
        "TransactionType": "8",
        "CardType": "041"
      },
      "AccountNumber": "931841152456512031139669",
      "CardDiscretionaryBlockData": "230310695604281034994250661257074869374629647420226",  // ❌ ACTUAL "230310695604281034994250661257074869374629647420226" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "01E7865C24EC5E7940C99077C355A4A48027",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053421",
      "ApprovalNumber": "TH3CJE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "EAZCENUS7TT14C1KQ96K47YD096VA4CVQRUTAF4Y3PCFCR1AN8",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `230310695604281034994250661257074869374629647420226` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-005342.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005342.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>142783140753605116303464242600248713603150318097273</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005343</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>209081606421038829678775757764214958845407470231339</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005367</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>225504830655933331952169000978276463411511770206982</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005335</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>230310695604281034994250661257074869374629647420226</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005342</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>295504042234481740032477723872802965839842341935068</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005344</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>497334670058026082066252904783341653325014410243774</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005427, TC-005427 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>518172234246766591814175178195323634254024816737651</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005436</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>802649219170414723915415420811762341799157803647019</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005435, TC-005435 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>984055956881808678607118504300492239926257085379880</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005428</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-005412**<br>**Test case IDs:** TC-005412<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-005412** (BR12_TS4_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-005412** (BR12_TS4_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005412.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005412.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "821493568509214961864376",
      "CardDiscretionaryBlockData": "MS032775",
      "EncryptedPINBlockData": "DAD88123B3C409BB7EBA51548C43786001D4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054121",
      "ApprovalNumber": "IHPF9R",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T024426004A688168218463660972C810132",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6939767439",
      "CustomerLastName": "L4XXGYJFUSWUP8241OK9PSYM",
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
      "TokenPANSuffix": "1790",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-005412.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005412.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-005412</td></tr></tbody></table>

</details>

---

## Defect 8: Transaction type not supported for check processing (Purchase only)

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

**32 test cases · 0 test data files** (32 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 32 · `needs_client_input` 12 · `requires_review` 32<br>**Example:** **TC-005421**<br>**Test case IDs:** TC-005339..TC-005346, TC-005421..TC-005426, TC-005429..TC-005434, TC-005437..TC-005442, TC-005445..TC-005450<br>

<details><summary>All 32 test cases (ID - name)</summary>

• TC-005339 (BR12_TS1_TC19) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005340 (BR12_TS1_TC20) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005341 (BR12_TS1_TC21) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005342 (BR12_TS1_TC22) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005343 (BR12_TS1_TC23) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-005344 (BR12_TS1_TC24) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005345 (BR12_TS1_TC25) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005346 (BR12_TS1_TC26) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-005421** (BR12_TS5_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005422 (BR12_TS5_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005423 (BR12_TS5_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005424 (BR12_TS5_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005425 (BR12_TS5_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005426 (BR12_TS5_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005429 (BR12_TS6_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005430 (BR12_TS6_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005431 (BR12_TS6_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005432 (BR12_TS6_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005433 (BR12_TS6_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005434 (BR12_TS6_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005437 (BR12_TS7_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005438 (BR12_TS7_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005439 (BR12_TS7_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005440 (BR12_TS7_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005445 (BR12_TS8_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005446 (BR12_TS8_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005447 (BR12_TS8_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005448 (BR12_TS8_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005449 (BR12_TS8_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005450 (BR12_TS8_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-015` · High

</td>
<td align="left" valign="top">

**Test cases for check processing (Purchase only) use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for check processing (Purchase only); the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Check test cases use Authorization Only, Mail/Phone, Merchandise Return, Reversal (outside ECA/TeleCheck), Account Verification, Balance Inquiry, Cancellation and Time-out Reversal; 10.8.2 (p.132) supports only Purchase.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.2 Supported Transaction Types: "The following transaction is supported for check processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "This data element must be present in all Void transaction requests." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=249>)

</td>
<td align="left" valign="top">

**Worked example - TC-005421** (BR12_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for check processing (Purchase only)  [D-PRG-015]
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
    "tier": "ASSERT",
    "page": 403,
    "response_code": "2",
    "note": "Approved-Authorization only"
  }
}
```

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-005421.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005421.json>))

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
      "LocalDateandLocalTime": "0615251430",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for check processing (Purchase only) ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/certegy_check/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.132](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 32 occurrences of D-PRG-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>24</td><td>TC-005421, TC-005422, TC-005423, TC-005424, TC-005425, TC-005426, TC-005429, TC-005430, TC-005431, TC-005432, TC-005433, TC-005434, TC-005437, TC-005438, TC-005439, TC-005440, TC-005441, TC-005442, TC-005445, TC-005446, TC-005447, TC-005448, TC-005449, TC-005450</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005339</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>7</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005341</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>8</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005342</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005346</td></tr><tr><td>6</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005340</td></tr><tr><td>7</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005345</td></tr><tr><td>8</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005344</td></tr><tr><td>9</td><td><code>/tx_legs/0/code</code></td><td><code>Z</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005343</td></tr></tbody></table>

</details>

---

## Defect 9: Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format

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

**104 test cases · 128 test data files** (89 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 104 · `needs_client_input` 70 · `requires_review` 103<br>**Example:** **TC-005312**<br>**Test case IDs:** TC-005312, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005341, TC-005345..TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420..TC-005454<br>

<details><summary>All 104 test cases (ID - name)</summary>

• **TC-005312** (BR12_TS1_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005314 (BR12_TS1_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005315 (BR12_TS1_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005316 (BR12_TS1_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005318 (BR12_TS1_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005319 (BR12_TS1_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005324 (BR12_TS1_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005325 (BR12_TS1_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005326 (BR12_TS1_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005327 (BR12_TS1_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005328 (BR12_TS1_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-005329 (BR12_TS1_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005330 (BR12_TS1_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-005331 (BR12_TS1_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005332 (BR12_TS1_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005335 (BR12_TS1_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-005336 (BR12_TS1_TC17) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005338 (BR12_TS1_TC18) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005339 (BR12_TS1_TC19) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005340 (BR12_TS1_TC20) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005341 (BR12_TS1_TC21) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005345 (BR12_TS1_TC25) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005346 (BR12_TS1_TC26) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-005347 (BR12_TS2_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005349 (BR12_TS2_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005350 (BR12_TS2_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005351 (BR12_TS2_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005353 (BR12_TS2_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005354 (BR12_TS2_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005359 (BR12_TS2_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005360 (BR12_TS2_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005361 (BR12_TS2_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005362 (BR12_TS2_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005363 (BR12_TS2_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005364 (BR12_TS2_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005367 (BR12_TS2_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005368 (BR12_TS2_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005370 (BR12_TS2_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005371 (BR12_TS3_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005373 (BR12_TS3_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005374 (BR12_TS3_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005375 (BR12_TS3_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005377 (BR12_TS3_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005378 (BR12_TS3_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005383 (BR12_TS3_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005384 (BR12_TS3_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005385 (BR12_TS3_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005386 (BR12_TS3_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005387 (BR12_TS3_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005388 (BR12_TS3_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005389 (BR12_TS3_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005392 (BR12_TS3_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005393 (BR12_TS3_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005395 (BR12_TS3_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005396 (BR12_TS4_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005398 (BR12_TS4_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005399 (BR12_TS4_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005400 (BR12_TS4_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005402 (BR12_TS4_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005403 (BR12_TS4_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005408 (BR12_TS4_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005409 (BR12_TS4_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005410 (BR12_TS4_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005411 (BR12_TS4_TC10) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-005412 (BR12_TS4_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-005413 (BR12_TS4_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005414 (BR12_TS4_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005417 (BR12_TS4_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005418 (BR12_TS4_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005420 (BR12_TS4_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005421 (BR12_TS5_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005422 (BR12_TS5_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005423 (BR12_TS5_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005424 (BR12_TS5_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005425 (BR12_TS5_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005426 (BR12_TS5_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005427 (BR12_TS5_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005428 (BR12_TS5_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined<br>• TC-005429 (BR12_TS6_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005430 (BR12_TS6_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005431 (BR12_TS6_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005432 (BR12_TS6_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005433 (BR12_TS6_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005434 (BR12_TS6_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005435 (BR12_TS6_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005436 (BR12_TS6_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005437 (BR12_TS7_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005438 (BR12_TS7_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005439 (BR12_TS7_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005440 (BR12_TS7_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005443 (BR12_TS7_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005444 (BR12_TS7_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005445 (BR12_TS8_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005446 (BR12_TS8_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005447 (BR12_TS8_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005448 (BR12_TS8_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005449 (BR12_TS8_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005450 (BR12_TS8_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005451 (BR12_TS8_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005452 (BR12_TS8_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005453 (BR12_TS7_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005454 (BR12_TS43_TC1) - BUYPASS ATL105 Certegy Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-009` · Medium

</td>
<td align="left" valign="top">

**Alternate MICR Indicator Y is sent only when the MICR data is in the alternate RAW TOAD format; TAC-format MICR data leaves it empty.**<br><br>**Why this is a defect:** 2026-5 defines the TAC format (T...A...C...) and states that Y indicates that the Alternate MICR format is being sent.<br><br>**Effect:** The host parses TAC data as RAW TOAD, so the routing, account and check numbers are read incorrectly.<br><br>**Fix:** Leave Alternate MICR Indicator empty for TAC-format MICR data, or send RAW TOAD MICR data with Y.<br><br>**Review:** ❌ confirmed - Alternate MICR Indicator Y (alternate RAW TOAD format, p.243 and p.245) is sent with TAC-format MICR data (T...A...C..., p.242).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.242 (12-25)**, 12.9 Check Data Segment: "Full MICR Line – TAC Format -  Example T999999999A999999999999999999C999999" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=242>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.243 (12-26)**, 12.9 Check Data Segment: "Merchants who want support for the RAW MICR format should send Alternate MICR Indicator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=243>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.245 (12-28)**, 12.9 Check Data Segment: "Value ‘Y’ - Indicates that the Alternate MICR format is being sent from the terminal." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=245>)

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
      "AlternateMICRIND": "Y"  // ❌ ACTUAL "Y" → ✅ EXPECTED: (empty) for TAC-format MICR data - Y only with RAW TOAD MICR data  [D-FLD-009]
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

**What is wrong:** Step 1 **Check Data Segment → AlternateMICRIND**<br>• **Actual** = `Y` ❌<br>• **Expected** = (empty) for TAC-format MICR data - Y only with RAW TOAD MICR data ✅<br>• **Note**: MICR Data T947786221A297608833019943615C353730 is in TAC format (T...A...C...)<br><br>**Check by hand:** [TD-TC-005312.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>) → `/Financial Transaction Request/Check Data Segment/AlternateMICRIND` → [PDF p.242](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=242>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 128 occurrences of D-FLD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Check Data Segment/AlternateMICRIND</code></td><td><code>Y</code></td><td>(empty) for TAC-format MICR data - Y only with RAW TOAD MICR data</td><td>128</td><td>TC-005312, TC-005314, TC-005315, TC-005316, TC-005318, TC-005319, TC-005324, TC-005325, TC-005326, TC-005327, TC-005328, TC-005329, TC-005330, TC-005331, TC-005331 (step 2), TC-005332, TC-005335, TC-005336, TC-005338, TC-005339, TC-005340, TC-005341, TC-005345, TC-005346, TC-005347, TC-005349, TC-005350, TC-005351, TC-005353, TC-005354, TC-005359, TC-005360, TC-005361, TC-005362, TC-005363, TC-005363 (step 2), TC-005364, TC-005367, TC-005368, TC-005370, TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005386, TC-005387, TC-005388, TC-005388 (step 2), TC-005389, TC-005392, TC-005393, TC-005395, TC-005396, TC-005398, TC-005399, TC-005400, TC-005402, TC-005403, TC-005408, TC-005409, TC-005410, TC-005411, TC-005412, TC-005413, TC-005413 (step 2), TC-005414, TC-005417, TC-005418, TC-005420, TC-005421, TC-005422, TC-005422 (step 2), TC-005423, TC-005423 (step 2), TC-005424, TC-005424 (step 2), TC-005425, TC-005425 (step 2), TC-005426, TC-005427, TC-005427 (step 2), TC-005428, TC-005429, TC-005430, TC-005430 (step 2), TC-005431, TC-005431 (step 2), TC-005432, TC-005432 (step 2), TC-005433, TC-005433 (step 2), TC-005434, TC-005435, TC-005435 (step 2), TC-005436, TC-005437, TC-005438, TC-005438 (step 2), TC-005439, TC-005439 (step 2), TC-005440, TC-005440 (step 2), TC-005441, TC-005441 (step 2), TC-005442, TC-005443, TC-005443 (step 2), TC-005444, TC-005445, TC-005446, TC-005446 (step 2), TC-005447, TC-005447 (step 2), TC-005448, TC-005448 (step 2), TC-005449, TC-005449 (step 2), TC-005450, TC-005451, TC-005451 (step 2), TC-005452, TC-005453, TC-005454</td></tr></tbody></table>

</details>

---

## Defect 10: Manually entered check lacks the driver's license data its check processor requires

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

**25 test cases · 31 test data files** (20 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-005371**<br>**Test case IDs:** TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005385, TC-005387..TC-005389, TC-005392..TC-005393, TC-005395, TC-005437..TC-005444, TC-005453..TC-005454<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-005371** (BR12_TS3_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005373 (BR12_TS3_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005374 (BR12_TS3_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005375 (BR12_TS3_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005377 (BR12_TS3_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005378 (BR12_TS3_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005383 (BR12_TS3_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005384 (BR12_TS3_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005385 (BR12_TS3_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005387 (BR12_TS3_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005388 (BR12_TS3_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005389 (BR12_TS3_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005392 (BR12_TS3_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005393 (BR12_TS3_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005395 (BR12_TS3_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005437 (BR12_TS7_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005438 (BR12_TS7_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005439 (BR12_TS7_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005440 (BR12_TS7_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005443 (BR12_TS7_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005444 (BR12_TS7_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005453 (BR12_TS7_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005454 (BR12_TS43_TC1) - BUYPASS ATL105 Certegy Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-011` · Medium

</td>
<td align="left" valign="top">

**For manual check entry, Certegy requires driver's license, alphabetical State Code and date of birth; ECA/TeleCheck requires driver's license and State Code.**<br><br>**Why this is a defect:** 2026-5 section 10.8.1.2 lists these identification fields as required by the named check processors when manual data entry is used.<br><br>**Effect:** The check processor cannot identify the check writer, so the manual check test does not send a processable request.<br><br>**Fix:** Populate Driver's License, State Code (and Date of Birth for Certegy) in the Check Data Segment for manual entries.<br><br>**Review:** ❌ confirmed - Manually entered Certegy and ECA/TeleCheck checks omit the driver's license, State Code (and date of birth for Certegy) that p.132 requires.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "The following check processor requires driver’s license data, the alphabetical State Code (See Appendix D, Valid State Codes), and date of birth for check processing when manual data entry is used:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "Certegy (Formerly Telecredit)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "The following check processors require driver’s license data and the alphabetical State Code (See Appendix D, Valid State Codes), for check processing when manual data entry is used:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)

</td>
<td align="left" valign="top">

**Worked example - TC-005371** (BR12_TS3_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005371.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005371.json>))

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
      "AccountNumber": "333273257422504132371158",
      "CardDiscretionaryBlockData": "NA100382",
      "EncryptedPINBlockData": "BC67B385818A78148A088895FB5D317D8169",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053711",
      "ApprovalNumber": "RX4F1Z",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T985840357A422226736624300337C399479",
      "DriversLicense": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the driver's license number - required by Certegy for manual check entry  [D-PRS-011]
      "StateCode": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the alphabetical State Code (Appendix D) - required by Certegy for manual check entry  [D-PRS-011]
      "DateofBirth": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the date of birth (MMDDYYYY) - required by Certegy for manual check entry  [D-PRS-011]
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6033468023",
      "CustomerLastName": "M40ZAL5Y7C0ECDHLM3TII0DL",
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
          "VariableInformation": "011"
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

**What is wrong:** Step 1 **Check Data Segment → DriversLicense**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the driver's license number - required by Certegy for manual check entry ✅<br>• **Note**: POS Entry Mode 011 (manual entry)<br><br>**Check by hand:** [TD-TC-005371.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005371.json>) → `/Financial Transaction Request/Check Data Segment/DriversLicense` → [PDF p.132](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 93 occurrences of D-PRS-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Check Data Segment/DateofBirth</code></td><td><code>(empty)</code></td><td>the date of birth (MMDDYYYY) - required by Certegy for manual check entry</td><td>31</td><td>TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005387, TC-005388, TC-005388 (step 2), TC-005389, TC-005392, TC-005393, TC-005395, TC-005437, TC-005438, TC-005438 (step 2), TC-005439, TC-005439 (step 2), TC-005440, TC-005440 (step 2), TC-005441, TC-005441 (step 2), TC-005442, TC-005443, TC-005443 (step 2), TC-005444, TC-005453, TC-005454</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Check Data Segment/DriversLicense</code></td><td><code>(empty)</code></td><td>the driver's license number - required by Certegy for manual check entry</td><td>31</td><td>TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005387, TC-005388, TC-005388 (step 2), TC-005389, TC-005392, TC-005393, TC-005395, TC-005437, TC-005438, TC-005438 (step 2), TC-005439, TC-005439 (step 2), TC-005440, TC-005440 (step 2), TC-005441, TC-005441 (step 2), TC-005442, TC-005443, TC-005443 (step 2), TC-005444, TC-005453, TC-005454</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Check Data Segment/StateCode</code></td><td><code>(empty)</code></td><td>the alphabetical State Code (Appendix D) - required by Certegy for manual check entry</td><td>31</td><td>TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005387, TC-005388, TC-005388 (step 2), TC-005389, TC-005392, TC-005393, TC-005395, TC-005437, TC-005438, TC-005438 (step 2), TC-005439, TC-005439 (step 2), TC-005440, TC-005440 (step 2), TC-005441, TC-005441 (step 2), TC-005442, TC-005443, TC-005443 (step 2), TC-005444, TC-005453, TC-005454</td></tr></tbody></table>

</details>

---

## Defect 11: Local Date and Local Time sent on a transaction that does not carry it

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

## Defect 12: Manually keyed check is sent without its Check Number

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

**25 test cases · 31 test data files** (20 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-005371**<br>**Test case IDs:** TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005385, TC-005387..TC-005389, TC-005392..TC-005393, TC-005395, TC-005437..TC-005444, TC-005453..TC-005454<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-005371** (BR12_TS3_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005373 (BR12_TS3_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005374 (BR12_TS3_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005375 (BR12_TS3_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005377 (BR12_TS3_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005378 (BR12_TS3_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005383 (BR12_TS3_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005384 (BR12_TS3_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005385 (BR12_TS3_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005387 (BR12_TS3_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005388 (BR12_TS3_TC12) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005389 (BR12_TS3_TC13) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005392 (BR12_TS3_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005393 (BR12_TS3_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005395 (BR12_TS3_TC16) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005437 (BR12_TS7_TC2) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005438 (BR12_TS7_TC3) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005439 (BR12_TS7_TC4) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005440 (BR12_TS7_TC5) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005441 (BR12_TS7_TC6) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005442 (BR12_TS7_TC7) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005443 (BR12_TS7_TC8) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005444 (BR12_TS7_TC9) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005453 (BR12_TS7_TC1) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005454 (BR12_TS43_TC1) - BUYPASS ATL105 Certegy Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-010` · Medium

</td>
<td align="left" valign="top">

**When check data is keyed (PAN Entry Mode 01), Field 8 Check Number is required.**<br><br>**Why this is a defect:** 2026-5 marks Check Number as required for manually keyed check data.<br><br>**Effect:** The check cannot be identified by the check service, so the keyed check test does not exercise a valid request.<br><br>**Fix:** Send the check number (up to 8 characters) on manually keyed check requests.<br><br>**Review:** ❌ confirmed - Manually keyed checks (PAN Entry Mode 01) are sent without Check Number, which p.244 requires for manually keyed check data.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.244 (12-27)**, 12.9 Check Data Segment: "Identifies the check number.  Required for manually keyed check data." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=244>)

</td>
<td align="left" valign="top">

**Worked example - TC-005371** (BR12_TS3_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005371.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005371.json>))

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
      "AccountNumber": "333273257422504132371158",
      "CardDiscretionaryBlockData": "NA100382",
      "EncryptedPINBlockData": "BC67B385818A78148A088895FB5D317D8169",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053711",
      "ApprovalNumber": "RX4F1Z",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T985840357A422226736624300337C399479",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the check number (up to 8 characters; required for manually keyed check data)  [D-PRS-010]
      "CustomerPhoneNumber": "6033468023",
      "CustomerLastName": "M40ZAL5Y7C0ECDHLM3TII0DL",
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
          "VariableInformation": "011"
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

**What is wrong:** Step 1 **Check Data Segment → CheckNumber**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the check number (up to 8 characters; required for manually keyed check data) ✅<br>• **Note**: POS Entry Mode 011 (manual/keyed)<br><br>**Check by hand:** [TD-TC-005371.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005371.json>) → `/Financial Transaction Request/Check Data Segment/CheckNumber` → [PDF p.244](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=244>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 31 occurrences of D-PRS-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Check Data Segment/CheckNumber</code></td><td><code>(empty)</code></td><td>the check number (up to 8 characters; required for manually keyed check data)</td><td>31</td><td>TC-005371, TC-005373, TC-005374, TC-005375, TC-005377, TC-005378, TC-005383, TC-005384, TC-005385, TC-005387, TC-005388, TC-005388 (step 2), TC-005389, TC-005392, TC-005393, TC-005395, TC-005437, TC-005438, TC-005438 (step 2), TC-005439, TC-005439 (step 2), TC-005440, TC-005440 (step 2), TC-005441, TC-005441 (step 2), TC-005442, TC-005443, TC-005443 (step 2), TC-005444, TC-005453, TC-005454</td></tr></tbody></table>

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

## Defect 14: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-005336**<br>**Test case IDs:** TC-005336, TC-005368, TC-005393, TC-005418<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005336** (BR12_TS1_TC17) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005368 (BR12_TS2_TC14) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005393 (BR12_TS3_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005418 (BR12_TS4_TC15) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-005336** (BR12_TS1_TC17) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005336.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005336.json>))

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
      "SequenceNumber": "053361",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-005336.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005336.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-005336, TC-005368, TC-005393, TC-005418</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-005412**<br>**Test case IDs:** TC-005412<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-005412** (BR12_TS4_TC11) - BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-005412** (BR12_TS4_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005412.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005412.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "821493568509214961864376",
      "CardDiscretionaryBlockData": "MS032775",
      "EncryptedPINBlockData": "DAD88123B3C409BB7EBA51548C43786001D4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054121",
      "ApprovalNumber": "IHPF9R",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T024426004A688168218463660972C810132",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6939767439",
      "CustomerLastName": "L4XXGYJFUSWUP8241OK9PSYM",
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
      "TokenPANSuffix": "1790",  // ❌ ACTUAL "1790" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `1790` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-005412.json](<../../../Full-run-11_Dec/certegy_check/test_data/TD-TC-005412.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>1790</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-005412</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 8 candidate(s) not reported: intended violation of a negative test class<br>• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011439Z` · 2026-12-13 01:14 UTC
