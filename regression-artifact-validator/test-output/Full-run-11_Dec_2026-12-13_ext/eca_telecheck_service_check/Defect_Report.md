# Full-run-11_Dec - eca_telecheck_service_check (BR13 BUYPASS ATL105 ECA/ TeleCheck Service Check): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/eca_telecheck_service_check](<../../../Full-run-11_Dec/eca_telecheck_service_check>) - BR `eca_telecheck_service_check` (BR13 BUYPASS ATL105 ECA/ TeleCheck Service Check, build `full-atl105-58fd38e3a8`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

106 TCs (91 positive / 15 negative; 32 multi-step) · 142 test data files · 60 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 106; **status_reasons:** `pending_sme` 106 · `needs_client_input` 58 · `requires_review` 105 (of 106 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 106 of these test cases (status_reasons: `pending_sme` 106 · `needs_client_input` 58 · `requires_review` 105).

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

Rules on 100%: 142/142 test data files and 106/106 test cases evaluated by 142 rules; AI review: 27/27 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**11 defects** (10 test data · 1 test design · 0 BR / scenario) in 106 test cases and 142 test data files; High 6 · Medium 5 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-PRS-009</code> Check Account Number does not carry the check's MICR data</td><td>Test data defect</td><td>High</td><td>105</td><td>129</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>56</td><td>68</td></tr>
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>4</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>5</td><td><code>D-PRS-012</code> ECA/TeleCheck void request is sent without the original Trace ID</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>6</td><td><code>D-PRG-015</code> Transaction type not supported for check processing (Purchase only)</td><td>Test design defect</td><td>High</td><td>31</td><td>0</td></tr>
<tr><td>7</td><td><code>D-FLD-009</code> Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format</td><td>Test data defect</td><td>Medium</td><td>103</td><td>127</td></tr>
<tr><td>8</td><td><code>D-PRS-011</code> Manually entered check lacks the driver's license data its check processor requires</td><td>Test data defect</td><td>Medium</td><td>25</td><td>31</td></tr>
<tr><td>9</td><td><code>D-PRS-010</code> Manually keyed check is sent without its Check Number</td><td>Test data defect</td><td>Medium</td><td>25</td><td>31</td></tr>
<tr><td>10</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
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

**105 test cases · 129 test data files** (91 positive / 14 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 58 · `requires_review` 104<br>**Example:** **TC-005455**<br>**Test case IDs:** TC-005455, TC-005457..TC-005459, TC-005461..TC-005462, TC-005467..TC-005470, TC-005473..TC-005477, TC-005481, TC-005483..TC-005492, TC-005494..TC-005496, TC-005498..TC-005499, TC-005504..TC-005506, TC-005509..TC-005511, TC-005514..TC-005515, TC-005517..TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005535..TC-005538, TC-005541..TC-005542, TC-005544..TC-005545, TC-005547..TC-005549, TC-005551..TC-005552, TC-005557..TC-005559, TC-005562..TC-005564, TC-005567..TC-005568, TC-005570..TC-005577, TC-005579..TC-005603, TC-005605..TC-005606<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-005455** (BR13_TS1_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005457 (BR13_TS1_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005458 (BR13_TS1_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005459 (BR13_TS1_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005461 (BR13_TS1_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005462 (BR13_TS1_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005467 (BR13_TS1_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005468 (BR13_TS1_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005469 (BR13_TS1_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005470 (BR13_TS1_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005473 (BR13_TS1_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved<br>• TC-005474 (BR13_TS1_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005475 (BR13_TS1_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-005476 (BR13_TS1_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005477 (BR13_TS1_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005481 (BR13_TS1_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005483 (BR13_TS1_TC17) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005484 (BR13_TS1_TC18) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005485 (BR13_TS1_TC19) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005486 (BR13_TS1_TC20) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005487 (BR13_TS1_TC21) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005488 (BR13_TS1_TC22) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-005489 (BR13_TS1_TC23) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005490 (BR13_TS1_TC24) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005491 (BR13_TS1_TC25) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-005492 (BR13_TS2_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005494 (BR13_TS2_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005495 (BR13_TS2_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005496 (BR13_TS2_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005498 (BR13_TS2_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005499 (BR13_TS2_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005504 (BR13_TS2_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005505 (BR13_TS2_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005506 (BR13_TS2_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005509 (BR13_TS2_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved (support to confirm)<br>• TC-005510 (BR13_TS2_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005511 (BR13_TS2_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005514 (BR13_TS2_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005515 (BR13_TS2_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005517 (BR13_TS2_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005518 (BR13_TS3_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005520 (BR13_TS3_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005521 (BR13_TS3_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005522 (BR13_TS3_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005524 (BR13_TS3_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005525 (BR13_TS3_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005530 (BR13_TS3_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005531 (BR13_TS3_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005532 (BR13_TS3_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005535 (BR13_TS3_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Check Data Segment → approved (support to confirm)<br>• TC-005536 (BR13_TS3_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005537 (BR13_TS3_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005538 (BR13_TS3_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005541 (BR13_TS3_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005542 (BR13_TS3_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005544 (BR13_TS3_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005545 (BR13_TS4_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005547 (BR13_TS4_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005548 (BR13_TS4_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005549 (BR13_TS4_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005551 (BR13_TS4_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005552 (BR13_TS4_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005557 (BR13_TS4_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005558 (BR13_TS4_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005559 (BR13_TS4_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005562 (BR13_TS4_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Check Data Segment → approved (support to confirm)<br>• TC-005563 (BR13_TS4_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005564 (BR13_TS4_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005567 (BR13_TS4_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005568 (BR13_TS4_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005570 (BR13_TS4_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005571 (BR13_TS5_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005572 (BR13_TS5_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005573 (BR13_TS5_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005574 (BR13_TS5_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005575 (BR13_TS5_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005576 (BR13_TS5_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005577 (BR13_TS5_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005579 (BR13_TS6_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005580 (BR13_TS6_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005581 (BR13_TS6_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005582 (BR13_TS6_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005583 (BR13_TS6_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005584 (BR13_TS6_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005585 (BR13_TS6_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005586 (BR13_TS6_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005587 (BR13_TS7_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005588 (BR13_TS7_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005589 (BR13_TS7_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005590 (BR13_TS7_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005591 (BR13_TS7_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005592 (BR13_TS7_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005593 (BR13_TS7_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005594 (BR13_TS7_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005595 (BR13_TS8_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005596 (BR13_TS8_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005597 (BR13_TS8_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005598 (BR13_TS8_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005599 (BR13_TS8_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005600 (BR13_TS8_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005601 (BR13_TS8_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005602 (BR13_TS8_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005603 (BR13_TS7_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005605 (BR13_TS43_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)<br>• TC-005606 (BR13_TS8_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Terminal Identifier omitted → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-009` · High

</td>
<td align="left" valign="top">

**In a check transaction the Account Number holds the MICR data (up to 23 bytes) or, where the service requires it, the driver's license number.**<br><br>**Why this is a defect:** 2026-5 states that all MICR data up to 23 bytes is included in Account Number and that MICR Data is also included in Account Number of Segment 100.<br><br>**Effect:** The host verifies the check against a number unrelated to the MICR line, so the check authorization cannot be performed as designed.<br><br>**Fix:** Put the check's MICR data (first 23 bytes) - or the driver's license number where the service requires it - in Account Number.<br><br>**Review:** ❌ confirmed - The check Account Number is a 24-digit number unrelated to the MICR data, while p.366 and p.441 require the MICR data (or the driver's license) in Account Number.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.366 (13-26)**, 13.2 Element 2 Account Number: "All MICR data (scanned or manually entered) up to 23 bytes are included in this field." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=366>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.441 (13-101)**, 13.2 Element 122 MICR Data: "MICR Data is also included in Account Number (Element No. 2) of the Standard Message Data Segment (Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=441>)

</td>
<td align="left" valign="top">

**Worked example - TC-005455** (BR13_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005455.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005455.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",  // ❌ ACTUAL "545150668703239876567751" → ✅ EXPECTED: the check's MICR data (first 23 bytes: T351042614A377516545789) or the driver's license number  [D-PRS-009]
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054551",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → AccountNumber**<br>• **Actual** = `545150668703239876567751` ❌<br>• **Expected** = the check's MICR data (first 23 bytes: T351042614A377516545789) or the driver's license number ✅<br>• **Note**: MICR Data of Segment 110: T351042614A377516545789460978C074783<br><br>**Check by hand:** [TD-TC-005455.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005455.json>) → `/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber` → [PDF p.366](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=366>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 129 occurrences of D-PRS-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>013789222251852870068001</code></td><td>the check's MICR data (first 23 bytes: T960998794A680037000589) or the driver's license number</td><td>2</td><td>TC-005580, TC-005580 (step 2)</td></tr><tr><td>2</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>028471658095567447582267</code></td><td>the check's MICR data (first 23 bytes: T113314613A183364485783) or the driver's license number</td><td>2</td><td>TC-005598, TC-005598 (step 2)</td></tr><tr><td>3</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>069764306170130734702586</code></td><td>the check's MICR data (first 23 bytes: 0MP4WR7AXFW6A4OJMGM61IN) or the driver's license number</td><td>1</td><td>TC-005487</td></tr><tr><td>4</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>070368335283935039124935</code></td><td>the check's MICR data (first 23 bytes: T569797350A323305876116) or the driver's license number</td><td>2</td><td>TC-005588, TC-005588 (step 2)</td></tr><tr><td>5</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>087414262733429972966271</code></td><td>the check's MICR data (first 23 bytes: T323529084A391383415625) or the driver's license number</td><td>1</td><td>TC-005490</td></tr><tr><td>6</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>099677739387854521485881</code></td><td>the check's MICR data (first 23 bytes: T521392341A541284047753) or the driver's license number</td><td>1</td><td>TC-005509</td></tr><tr><td>7</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>144741782321543915752860</code></td><td>the check's MICR data (first 23 bytes: T865552017A949837174772) or the driver's license number</td><td>1</td><td>TC-005564</td></tr><tr><td>8</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>149035833513311651910770</code></td><td>the check's MICR data (first 23 bytes: T064718013A312854088973) or the driver's license number</td><td>2</td><td>TC-005585, TC-005585 (step 2)</td></tr><tr><td>9</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>161117328066561765691524</code></td><td>the check's MICR data (first 23 bytes: T353132863A677442589550) or the driver's license number</td><td>1</td><td>TC-005538</td></tr><tr><td>10</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>195031975396632505519856</code></td><td>the check's MICR data (first 23 bytes: T904358659A217635299867) or the driver's license number</td><td>1</td><td>TC-005510</td></tr><tr><td>11</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>249999329246611326119043</code></td><td>the check's MICR data (first 23 bytes: T685704162A101553988602) or the driver's license number</td><td>1</td><td>TC-005537</td></tr><tr><td>12</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>253057078063724454715773</code></td><td>the check's MICR data (first 23 bytes: T279368282A642060572482) or the driver's license number</td><td>1</td><td>TC-005485</td></tr><tr><td>13</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>267716640357209332150505</code></td><td>the check's MICR data (first 23 bytes: T055384344A422707237959) or the driver's license number</td><td>2</td><td>TC-005587, TC-005594</td></tr><tr><td>14</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>305567237575833796705677</code></td><td>the check's MICR data (first 23 bytes: T707809404A987973493927) or the driver's license number</td><td>2</td><td>TC-005593, TC-005593 (step 2)</td></tr><tr><td>15</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>318854353555120738920144</code></td><td>the check's MICR data (first 23 bytes: T782526550A442375602103) or the driver's license number</td><td>2</td><td>TC-005575, TC-005575 (step 2)</td></tr><tr><td>16</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>330998733561194318840954</code></td><td>the check's MICR data (first 23 bytes: T728894412A350531744714) or the driver's license number</td><td>1</td><td>TC-005491</td></tr><tr><td>17</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>359192247827864453857710</code></td><td>the check's MICR data (first 23 bytes: T985714566A114389388162) or the driver's license number</td><td>1</td><td>TC-005486</td></tr><tr><td>18</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>361178400073586348982394</code></td><td>the check's MICR data (first 23 bytes: T871205518A227206542185) or the driver's license number</td><td>13</td><td>TC-005518, TC-005520, TC-005521, TC-005522, TC-005524, TC-005525, TC-005530, TC-005531, TC-005532, TC-005536, TC-005541, TC-005542, TC-005544</td></tr><tr><td>19</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>388139575750264747678369</code></td><td>the check's MICR data (first 23 bytes: T764591371A181874567385) or the driver's license number</td><td>2</td><td>TC-005573, TC-005573 (step 2)</td></tr><tr><td>20</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>427798142749417537077524</code></td><td>the check's MICR data (first 23 bytes: T418782504A482047072130) or the driver's license number</td><td>2</td><td>TC-005597, TC-005597 (step 2)</td></tr><tr><td>21</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>428022425351401287376830</code></td><td>the check's MICR data (first 23 bytes: T736165812A271247409427) or the driver's license number</td><td>1</td><td>TC-005592</td></tr><tr><td>22</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>429020464817190241443886</code></td><td>the check's MICR data (first 23 bytes: T828788237A000289834797) or the driver's license number</td><td>2</td><td>TC-005579, TC-005586</td></tr><tr><td>23</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>441004187330989476640373</code></td><td>the check's MICR data (first 23 bytes: T911745567A354828615315) or the driver's license number</td><td>1</td><td>TC-005562</td></tr><tr><td>24</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>455880727772504399722134</code></td><td>the check's MICR data (first 23 bytes: T685704162A101553988602) or the driver's license number</td><td>1</td><td>TC-005537 (step 2)</td></tr><tr><td>25</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>463186091614949865510618</code></td><td>the check's MICR data (first 23 bytes: 0MP4WR7AXFW6A4OJMGM61IN) or the driver's license number</td><td>1</td><td>TC-005489</td></tr><tr><td>26</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>494193943056942534620090</code></td><td>the check's MICR data (first 23 bytes: T239415603A067364326599) or the driver's license number</td><td>2</td><td>TC-005589, TC-005589 (step 2)</td></tr><tr><td>27</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>499352962331940656671139</code></td><td>the check's MICR data (first 23 bytes: T733967064A067788874922) or the driver's license number</td><td>2</td><td>TC-005591, TC-005591 (step 2)</td></tr><tr><td>28</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>510270288624643605716640</code></td><td>the check's MICR data (first 23 bytes: 0MP4WR7AXFW6A4OJMGM61IN) or the driver's license number</td><td>1</td><td>TC-005488</td></tr><tr><td>29</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>526514411834742769925593</code></td><td>the check's MICR data (first 23 bytes: T064895491A660151574276) or the driver's license number</td><td>1</td><td>TC-005535</td></tr><tr><td>30</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>541246679260401837979156</code></td><td>the check's MICR data (first 23 bytes: T689353868A928990620630) or the driver's license number</td><td>12</td><td>TC-005492, TC-005494, TC-005495, TC-005496, TC-005498, TC-005499, TC-005504, TC-005505, TC-005506, TC-005514, TC-005515, TC-005517</td></tr><tr><td>31</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>545150668703239876567751</code></td><td>the check's MICR data (first 23 bytes: T351042614A377516545789) or the driver's license number</td><td>14</td><td>TC-005455, TC-005457, TC-005458, TC-005459, TC-005461, TC-005462, TC-005467, TC-005468, TC-005469, TC-005470, TC-005474, TC-005475, TC-005481, TC-005483</td></tr><tr><td>32</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>602998098890740001884501</code></td><td>the check's MICR data (first 23 bytes: T199019509A979399167999) or the driver's license number</td><td>1</td><td>TC-005563</td></tr><tr><td>33</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>603612062615127058721848</code></td><td>the check's MICR data (first 23 bytes: T911120689A241538143959) or the driver's license number</td><td>1</td><td>TC-005584</td></tr><tr><td>34</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>617745735029508421113033</code></td><td>the check's MICR data (first 23 bytes: T284480651A675533696553) or the driver's license number</td><td>1</td><td>TC-005606</td></tr><tr><td>35</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>635879858371712357810548</code></td><td>the check's MICR data (first 23 bytes: T199019509A979399167999) or the driver's license number</td><td>1</td><td>TC-005563 (step 2)</td></tr><tr><td>36</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>642612998550349110418737</code></td><td>the check's MICR data (first 23 bytes: T487801057A305414477964) or the driver's license number</td><td>2</td><td>TC-005590, TC-005590 (step 2)</td></tr><tr><td>37</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>647264253446789778642757</code></td><td>the check's MICR data (first 23 bytes: T723474644A733909732471) or the driver's license number</td><td>1</td><td>TC-005600</td></tr><tr><td>38</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>661997822770572577618271</code></td><td>the check's MICR data (first 23 bytes: T498322068A958271812031) or the driver's license number</td><td>1</td><td>TC-005603</td></tr><tr><td>39</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>712051180447849760302025</code></td><td>the check's MICR data (first 23 bytes: T497432033A872458814243) or the driver's license number</td><td>1</td><td>TC-005477</td></tr><tr><td>40</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>712840989537435890937262</code></td><td>the check's MICR data (first 23 bytes: T954353294A410656164743) or the driver's license number</td><td>2</td><td>TC-005583, TC-005583 (step 2)</td></tr><tr><td>41</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>715910987578371733076969</code></td><td>the check's MICR data (first 23 bytes: T772456866A316979210006) or the driver's license number</td><td>2</td><td>TC-005577, TC-005577 (step 2)</td></tr><tr><td>42</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>724364477947448466081366</code></td><td>the check's MICR data (first 23 bytes: T403652987A710161157692) or the driver's license number</td><td>1</td><td>TC-005476 (step 2)</td></tr><tr><td>43</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>738404382603995997365198</code></td><td>the check's MICR data (first 23 bytes: T654948098A099948269776) or the driver's license number</td><td>2</td><td>TC-005595, TC-005602</td></tr><tr><td>44</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>745024318824861083843505</code></td><td>the check's MICR data (first 23 bytes: T660168987A950788088069) or the driver's license number</td><td>2</td><td>TC-005582, TC-005582 (step 2)</td></tr><tr><td>45</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>777489637874958821334517</code></td><td>the check's MICR data (first 23 bytes: T517464194A163808694586) or the driver's license number</td><td>2</td><td>TC-005599, TC-005599 (step 2)</td></tr><tr><td>46</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>813180108142082390740627</code></td><td>the check's MICR data (first 23 bytes: T948852460A094853343893) or the driver's license number</td><td>2</td><td>TC-005572, TC-005572 (step 2)</td></tr><tr><td>47</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>820768357590977628663850</code></td><td>the check's MICR data (first 23 bytes: T883996459A514941597278) or the driver's license number</td><td>2</td><td>TC-005596, TC-005596 (step 2)</td></tr><tr><td>48</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>837844622610375548921456</code></td><td>the check's MICR data (first 23 bytes: T863808373A893515670353) or the driver's license number</td><td>1</td><td>TC-005576</td></tr><tr><td>49</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>900245956745830626225718</code></td><td>the check's MICR data (first 23 bytes: T159714098A579960418130) or the driver's license number</td><td>1</td><td>TC-005484</td></tr><tr><td>50</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>930677898769651102032985</code></td><td>the check's MICR data (first 23 bytes: T945174442A320890864813) or the driver's license number</td><td>2</td><td>TC-005581, TC-005581 (step 2)</td></tr><tr><td>51</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>937024945561340284285128</code></td><td>the check's MICR data (first 23 bytes: T394126739A987811122873) or the driver's license number</td><td>2</td><td>TC-005601, TC-005601 (step 2)</td></tr><tr><td>52</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>943643635085129782856894</code></td><td>the check's MICR data (first 23 bytes: T944903468A951983938075) or the driver's license number</td><td>1</td><td>TC-005571</td></tr><tr><td>53</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>955037948111735623333590</code></td><td>the check's MICR data (first 23 bytes: T261633638A803350060560) or the driver's license number</td><td>12</td><td>TC-005545, TC-005547, TC-005548, TC-005549, TC-005551, TC-005552, TC-005557, TC-005558, TC-005559, TC-005567, TC-005568, TC-005570</td></tr><tr><td>54</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>969746536146338151231148</code></td><td>the check's MICR data (first 23 bytes: T208800732A312993047971) or the driver's license number</td><td>1</td><td>TC-005511</td></tr><tr><td>55</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>976020151947404249338329</code></td><td>the check's MICR data (first 23 bytes: T267884617A618414051156) or the driver's license number</td><td>1</td><td>TC-005473</td></tr><tr><td>56</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>980881004241865883218341</code></td><td>the check's MICR data (first 23 bytes: T904358659A217635299867) or the driver's license number</td><td>1</td><td>TC-005510 (step 2)</td></tr><tr><td>57</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>984438976708747592358691</code></td><td>the check's MICR data (first 23 bytes: T403652987A710161157692) or the driver's license number</td><td>1</td><td>TC-005476</td></tr><tr><td>58</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>988300593644624257094599</code></td><td>the check's MICR data (first 23 bytes: T600381459A907626631055) or the driver's license number</td><td>2</td><td>TC-005574, TC-005574 (step 2)</td></tr><tr><td>59</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>988688548095995109445446</code></td><td>the check's MICR data (first 23 bytes: T568787704A550122243519) or the driver's license number</td><td>1</td><td>TC-005605</td></tr></tbody></table>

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

**56 test cases · 68 test data files** (50 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 56 · `needs_client_input` 29 · `requires_review` 56<br>**Example:** **TC-005455**<br>**Test case IDs:** TC-005455, TC-005457..TC-005459, TC-005461..TC-005462, TC-005467..TC-005470, TC-005473..TC-005477, TC-005481, TC-005483..TC-005492, TC-005494..TC-005496, TC-005498..TC-005499, TC-005504..TC-005506, TC-005509..TC-005511, TC-005514..TC-005515, TC-005517, TC-005571..TC-005577, TC-005579..TC-005586, TC-005604<br>

<details><summary>All 56 test cases (ID - name)</summary>

• **TC-005455** (BR13_TS1_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005457 (BR13_TS1_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005458 (BR13_TS1_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005459 (BR13_TS1_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005461 (BR13_TS1_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005462 (BR13_TS1_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005467 (BR13_TS1_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005468 (BR13_TS1_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005469 (BR13_TS1_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005470 (BR13_TS1_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005473 (BR13_TS1_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved<br>• TC-005474 (BR13_TS1_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005475 (BR13_TS1_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-005476 (BR13_TS1_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005477 (BR13_TS1_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005481 (BR13_TS1_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005483 (BR13_TS1_TC17) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005484 (BR13_TS1_TC18) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005485 (BR13_TS1_TC19) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005486 (BR13_TS1_TC20) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005487 (BR13_TS1_TC21) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-005488 (BR13_TS1_TC22) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-005489 (BR13_TS1_TC23) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005490 (BR13_TS1_TC24) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005491 (BR13_TS1_TC25) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-005492 (BR13_TS2_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005494 (BR13_TS2_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005495 (BR13_TS2_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005496 (BR13_TS2_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005498 (BR13_TS2_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005499 (BR13_TS2_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005504 (BR13_TS2_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005505 (BR13_TS2_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005506 (BR13_TS2_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005509 (BR13_TS2_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved (support to confirm)<br>• TC-005510 (BR13_TS2_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005511 (BR13_TS2_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005514 (BR13_TS2_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005515 (BR13_TS2_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005517 (BR13_TS2_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005571 (BR13_TS5_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005572 (BR13_TS5_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005573 (BR13_TS5_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005574 (BR13_TS5_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005575 (BR13_TS5_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005576 (BR13_TS5_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005577 (BR13_TS5_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005579 (BR13_TS6_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005580 (BR13_TS6_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005581 (BR13_TS6_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005582 (BR13_TS6_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005583 (BR13_TS6_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005584 (BR13_TS6_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005585 (BR13_TS6_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005586 (BR13_TS6_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005604 (BR13_TS2_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Required field Account Number omitted → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-005455** (BR13_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005455.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005455.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",  // ❌ ACTUAL "744336180522347612406510875057291290204476887684659" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054551",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `744336180522347612406510875057291290204476887684659` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-005455.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005455.json>) → `/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 68 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>074144484495964961563249359749081591474507701165131</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005574, TC-005574 (step 2)</td></tr><tr><td>2</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>116354493462874837403036068492017029569166741391799</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005576</td></tr><tr><td>3</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>145420699049251666928599147568439639558832040630693</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005476</td></tr><tr><td>4</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>151847185422105116467107337682840112497035494498722</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005581, TC-005581 (step 2)</td></tr><tr><td>5</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>197899510287475355348343658416637339769656937520495</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005509</td></tr><tr><td>6</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>233701514074797427172534936535252372937432489535533</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005484</td></tr><tr><td>7</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>237574578952514269193502818435459480320524756941740</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005571</td></tr><tr><td>8</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>251040690294747774464190240058084673095044455346352</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005585, TC-005585 (step 2)</td></tr><tr><td>9</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>312629453819813606221801152218510302119945999240453</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005572, TC-005572 (step 2)</td></tr><tr><td>10</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>361149099584618896512577042780834847444519946666273</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005510</td></tr><tr><td>11</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>372146743324162187352186804896367135250677739908975</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005476 (step 2)</td></tr><tr><td>12</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>412042338018884451213195393946984908917245176541202</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005604</td></tr><tr><td>13</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>422390459839008315402650758340759141442963021823542</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005485</td></tr><tr><td>14</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>445597562272866137684030457999582694765023702383413</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-005492, TC-005494, TC-005495, TC-005496, TC-005498, TC-005499, TC-005504, TC-005505, TC-005506, TC-005514, TC-005515, TC-005517</td></tr><tr><td>15</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>451897912648157533551054046041932361652796201538423</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005488</td></tr><tr><td>16</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>458175492761121122686540721605587954451855797760905</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005486</td></tr><tr><td>17</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>483868748407355516489896756287294589616053124188669</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005584</td></tr><tr><td>18</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>495136868734769303426374710429436722572033913083215</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005582, TC-005582 (step 2)</td></tr><tr><td>19</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>500248426492939866961845995746846656109937837922212</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005511</td></tr><tr><td>20</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>517193570135780271952796030280248149479680694184496</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005583, TC-005583 (step 2)</td></tr><tr><td>21</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>587958891697970214620556517056744719478197565889243</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005487</td></tr><tr><td>22</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>618381044476647379845320955591429883223957883175436</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005577, TC-005577 (step 2)</td></tr><tr><td>23</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>645099016693361595928694566568453468680700070765108</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005510 (step 2)</td></tr><tr><td>24</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>691044275870441142564600413538015144818427961861266</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005490</td></tr><tr><td>25</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>731442688128237426358638949101455098528204217998587</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005489</td></tr><tr><td>26</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>744336180522347612406510875057291290204476887684659</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-005455, TC-005457, TC-005458, TC-005459, TC-005461, TC-005462, TC-005467, TC-005468, TC-005469, TC-005470, TC-005474, TC-005475, TC-005481, TC-005483</td></tr><tr><td>27</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>800021218476010625227847503667986888328781381077913</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005579, TC-005586</td></tr><tr><td>28</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>849961351184374151285982181195664349161755220507409</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005473</td></tr><tr><td>29</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>897597606372623960455073226763789854756135583949772</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005477</td></tr><tr><td>30</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>919167563450819438340299328685599636975296461910646</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-005491</td></tr><tr><td>31</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>923311627308476549077628852923062614284177357906344</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005580, TC-005580 (step 2)</td></tr><tr><td>32</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>925292651640856981502664373979304144784175507759264</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005573, TC-005573 (step 2)</td></tr><tr><td>33</td><td><code>/ECA~1TeleCheck Service Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>949875347736323362051058410694880129247088796450802</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-005575, TC-005575 (step 2)</td></tr></tbody></table>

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 4 · `requires_review` 12<br>**Example:** **TC-005477**<br>**Test case IDs:** TC-005477, TC-005511, TC-005538, TC-005564, TC-005575..TC-005576, TC-005583..TC-005584, TC-005591..TC-005592, TC-005599..TC-005600<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-005477** (BR13_TS1_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005511 (BR13_TS2_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005538 (BR13_TS3_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005564 (BR13_TS4_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005575 (BR13_TS5_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005576 (BR13_TS5_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005583 (BR13_TS6_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005584 (BR13_TS6_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005591 (BR13_TS7_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005592 (BR13_TS7_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005599 (BR13_TS8_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005600 (BR13_TS8_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-005477** (BR13_TS1_TC15) · Positive · running_total<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request; step 2 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005477.step1.purchase.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005477.step1.purchase.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "712051180447849760302025",
      "CardDiscretionaryBlockData": "897597606372623960455073226763789854756135583949772",
      "EncryptedPINBlockData": "2716F8647BE25BA13A7AA3228E0EAB3976BE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054771",
      "ApprovalNumber": "Q4GTLB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T497432033A872458814243175183C540381",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "4488070497",
      "CustomerLastName": "GQUM4UCTAQ7LU3RNKF86V7ZY",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "9429669251",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "PZVNUNGDTYJ9QFSOERHVRSQ60",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

<br>**Step 2 - totals - Totals Request** ([TD-TC-005477.step2.totals.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005477.step2.totals.json>))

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
      "HardwareVersion": "F0ZCH4RN",
      "SoftwareVersion": "XE39BTFU",
      "FirmwareVersion": "VP5VVAGO",
      "SequenceNumber": "054772",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "ECA ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

**What is wrong:** Step 2 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-005477.step2.totals.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005477.step2.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>12</td><td>TC-005477 (step 2), TC-005511 (step 2), TC-005538 (step 2), TC-005564 (step 2), TC-005575 (step 3), TC-005576 (step 2), TC-005583 (step 3), TC-005584 (step 2), TC-005591 (step 3), TC-005592 (step 2), TC-005599 (step 3), TC-005600 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-005483**<br>**Test case IDs:** TC-005483, TC-005517, TC-005544, TC-005570<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005483** (BR13_TS1_TC17) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005517 (BR13_TS2_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005544 (BR13_TS3_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005570 (BR13_TS4_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-005483** (BR13_TS1_TC17) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005483.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005483.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054831",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "0984"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-005483.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005483.json>) → `/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-005483, TC-005517, TC-005544, TC-005570</td></tr></tbody></table>

</details>

---

## Defect 5: ECA/TeleCheck void request is sent without the original Trace ID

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-005487**<br>**Test case IDs:** TC-005487<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-005487** (BR13_TS1_TC21) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-012` · High

</td>
<td align="left" valign="top">

**Every ECA/TeleCheck void request carries the trace ID of the original ECA/TeleCheck transaction.**<br><br>**Why this is a defect:** 2026-5 states that ECA/TeleCheck Trace ID must be present in all Void transaction requests; Transaction Type 8 is the purchase reversal/void.<br><br>**Effect:** The check service cannot find the transaction to void, so the void is declined or voids the wrong item.<br><br>**Fix:** Carry the original transaction's ECA/TeleCheck Trace ID (runtime link) into the void.<br><br>**Review:** ❌ confirmed - The ECA/TeleCheck void (Transaction Type 8) carries no Trace ID although p.249 requires it in all Void transaction requests.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "Identifies the trace ID of the original ECA/ TeleCheck® transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=249>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "This data element must be present in all Void transaction requests." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=249>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Purchase reversal/void" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
<td align="left" valign="top">

**Worked example - TC-005487** (BR13_TS1_TC21) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 reversal (Transaction Type 8, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - reversal - ECA/TeleCheck Service Transaction Request** ([TD-TC-005487.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005487.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "046"
      },
      "AccountNumber": "069764306170130734702586",
      "CardDiscretionaryBlockData": "587958891697970214620556517056744719478197565889243",
      "EncryptedPINBlockData": "3C6C5AFDFC15FB23F2FB489A6C365162CBCE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054871",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the ECA/TeleCheck Trace ID of the original transaction  [D-PRS-012]
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **ECA/ TeleCheck Data Segment Format ® → ECATeleCheckTraceID**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the ECA/TeleCheck Trace ID of the original transaction ✅<br>• **Note**: void request (Purchase reversal)<br><br>**Check by hand:** [TD-TC-005487.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005487.json>) → `/ECA~1TeleCheck Service Transaction Request/ECA~1 TeleCheck Data Segment Format ®/ECATeleCheckTraceID` → [PDF p.249](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=249>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/ECA~1 TeleCheck Data Segment Format ®/ECATeleCheckTraceID</code></td><td><code>(empty)</code></td><td>the ECA/TeleCheck Trace ID of the original transaction</td><td>1</td><td>TC-005487</td></tr></tbody></table>

</details>

---

## Defect 6: Transaction type not supported for check processing (Purchase only)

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

**31 test cases · 0 test data files** (31 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 31 · `needs_client_input` 8 · `requires_review` 31<br>**Example:** **TC-005571**<br>**Test case IDs:** TC-005484..TC-005486, TC-005488..TC-005491, TC-005571..TC-005576, TC-005579..TC-005584, TC-005587..TC-005592, TC-005595..TC-005600<br>

<details><summary>All 31 test cases (ID - name)</summary>

• TC-005484 (BR13_TS1_TC18) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005485 (BR13_TS1_TC19) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005486 (BR13_TS1_TC20) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005488 (BR13_TS1_TC22) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-005489 (BR13_TS1_TC23) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-005490 (BR13_TS1_TC24) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005491 (BR13_TS1_TC25) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-005571** (BR13_TS5_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005572 (BR13_TS5_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005573 (BR13_TS5_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005574 (BR13_TS5_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005575 (BR13_TS5_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005576 (BR13_TS5_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005579 (BR13_TS6_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005580 (BR13_TS6_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005581 (BR13_TS6_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005582 (BR13_TS6_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005583 (BR13_TS6_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005584 (BR13_TS6_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005587 (BR13_TS7_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005588 (BR13_TS7_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005589 (BR13_TS7_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005590 (BR13_TS7_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005591 (BR13_TS7_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005592 (BR13_TS7_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005595 (BR13_TS8_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005596 (BR13_TS8_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005597 (BR13_TS8_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005598 (BR13_TS8_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005599 (BR13_TS8_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005600 (BR13_TS8_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-015` · High

</td>
<td align="left" valign="top">

**Test cases for check processing (Purchase only) use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for check processing (Purchase only); the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Check test cases use Authorization Only, Mail/Phone, Merchandise Return, Reversal (outside ECA/TeleCheck), Account Verification, Balance Inquiry, Cancellation and Time-out Reversal; 10.8.2 (p.132) supports only Purchase.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.2 Supported Transaction Types: "The following transaction is supported for check processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "This data element must be present in all Void transaction requests." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=249>)

</td>
<td align="left" valign="top">

**Worked example - TC-005571** (BR13_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "ECA/TeleCheck Service Transaction Request",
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

<br>**Step 1 - auth_only - ECA/TeleCheck Service Transaction Request** ([TD-TC-005571.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005571.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "046"
      },
      "AccountNumber": "943643635085129782856894",
      "CardDiscretionaryBlockData": "237574578952514269193502818435459480320524756941740",
      "EncryptedPINBlockData": "D85DD216F2BF2DBC802ECD604CA4B8F69167",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "055711",
      "ApprovalNumber": "XAWJC7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T944903468A951983938075138032C319973",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "4352293790",
      "CustomerLastName": "1D7E2XPVOFJZA3J9TC3QJBIS",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "8225742909",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "4T5HA6KVPT94ULPLO0C1MO9TY",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for check processing (Purchase only) ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.132](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 31 occurrences of D-PRG-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>24</td><td>TC-005571, TC-005572, TC-005573, TC-005574, TC-005575, TC-005576, TC-005579, TC-005580, TC-005581, TC-005582, TC-005583, TC-005584, TC-005587, TC-005588, TC-005589, TC-005590, TC-005591, TC-005592, TC-005595, TC-005596, TC-005597, TC-005598, TC-005599, TC-005600</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005484</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>7</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005486</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005491</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005485</td></tr><tr><td>6</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005490</td></tr><tr><td>7</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005489</td></tr><tr><td>8</td><td><code>/tx_legs/0/code</code></td><td><code>Z</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-005488</td></tr></tbody></table>

</details>

---

## Defect 7: Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format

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

**103 test cases · 127 test data files** (88 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 103 · `needs_client_input` 58 · `requires_review` 102<br>**Example:** **TC-005455**<br>**Test case IDs:** TC-005455, TC-005457..TC-005459, TC-005461..TC-005462, TC-005467..TC-005470, TC-005473..TC-005477, TC-005481, TC-005483..TC-005486, TC-005490..TC-005492, TC-005494..TC-005496, TC-005498..TC-005499, TC-005504..TC-005506, TC-005509..TC-005511, TC-005514..TC-005515, TC-005517..TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005535..TC-005538, TC-005541..TC-005542, TC-005544..TC-005545, TC-005547..TC-005549, TC-005551..TC-005552, TC-005557..TC-005559, TC-005562..TC-005564, TC-005567..TC-005568, TC-005570..TC-005577, TC-005579..TC-005606<br>

<details><summary>All 103 test cases (ID - name)</summary>

• **TC-005455** (BR13_TS1_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-005457 (BR13_TS1_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-005458 (BR13_TS1_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-005459 (BR13_TS1_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-005461 (BR13_TS1_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005462 (BR13_TS1_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-005467 (BR13_TS1_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-005468 (BR13_TS1_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-005469 (BR13_TS1_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-005470 (BR13_TS1_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-005473 (BR13_TS1_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved<br>• TC-005474 (BR13_TS1_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-005475 (BR13_TS1_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-005476 (BR13_TS1_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-005477 (BR13_TS1_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005481 (BR13_TS1_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005483 (BR13_TS1_TC17) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-005484 (BR13_TS1_TC18) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-005485 (BR13_TS1_TC19) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-005486 (BR13_TS1_TC20) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-005490 (BR13_TS1_TC24) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-005491 (BR13_TS1_TC25) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-005492 (BR13_TS2_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005494 (BR13_TS2_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005495 (BR13_TS2_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005496 (BR13_TS2_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005498 (BR13_TS2_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005499 (BR13_TS2_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005504 (BR13_TS2_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005505 (BR13_TS2_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005506 (BR13_TS2_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005509 (BR13_TS2_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved (support to confirm)<br>• TC-005510 (BR13_TS2_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005511 (BR13_TS2_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005514 (BR13_TS2_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005515 (BR13_TS2_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005517 (BR13_TS2_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005518 (BR13_TS3_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005520 (BR13_TS3_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005521 (BR13_TS3_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005522 (BR13_TS3_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005524 (BR13_TS3_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005525 (BR13_TS3_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005530 (BR13_TS3_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005531 (BR13_TS3_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005532 (BR13_TS3_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005535 (BR13_TS3_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Check Data Segment → approved (support to confirm)<br>• TC-005536 (BR13_TS3_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005537 (BR13_TS3_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005538 (BR13_TS3_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005541 (BR13_TS3_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005542 (BR13_TS3_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005544 (BR13_TS3_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005545 (BR13_TS4_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005547 (BR13_TS4_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005548 (BR13_TS4_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005549 (BR13_TS4_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005551 (BR13_TS4_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005552 (BR13_TS4_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005557 (BR13_TS4_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005558 (BR13_TS4_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005559 (BR13_TS4_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005562 (BR13_TS4_TC10) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Check Data Segment → approved (support to confirm)<br>• TC-005563 (BR13_TS4_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005564 (BR13_TS4_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005567 (BR13_TS4_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005568 (BR13_TS4_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005570 (BR13_TS4_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005571 (BR13_TS5_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-005572 (BR13_TS5_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-005573 (BR13_TS5_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-005574 (BR13_TS5_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-005575 (BR13_TS5_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-005576 (BR13_TS5_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-005577 (BR13_TS5_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-005579 (BR13_TS6_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-005580 (BR13_TS6_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005581 (BR13_TS6_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005582 (BR13_TS6_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005583 (BR13_TS6_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005584 (BR13_TS6_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005585 (BR13_TS6_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005586 (BR13_TS6_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005587 (BR13_TS7_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005588 (BR13_TS7_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005589 (BR13_TS7_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005590 (BR13_TS7_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005591 (BR13_TS7_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005592 (BR13_TS7_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005593 (BR13_TS7_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005594 (BR13_TS7_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005595 (BR13_TS8_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-005596 (BR13_TS8_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005597 (BR13_TS8_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005598 (BR13_TS8_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005599 (BR13_TS8_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005600 (BR13_TS8_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005601 (BR13_TS8_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005602 (BR13_TS8_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005603 (BR13_TS7_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005604 (BR13_TS2_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Required field Account Number omitted → declined (support to confirm)<br>• TC-005605 (BR13_TS43_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)<br>• TC-005606 (BR13_TS8_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Terminal Identifier omitted → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-009` · Medium

</td>
<td align="left" valign="top">

**Alternate MICR Indicator Y is sent only when the MICR data is in the alternate RAW TOAD format; TAC-format MICR data leaves it empty.**<br><br>**Why this is a defect:** 2026-5 defines the TAC format (T...A...C...) and states that Y indicates that the Alternate MICR format is being sent.<br><br>**Effect:** The host parses TAC data as RAW TOAD, so the routing, account and check numbers are read incorrectly.<br><br>**Fix:** Leave Alternate MICR Indicator empty for TAC-format MICR data, or send RAW TOAD MICR data with Y.<br><br>**Review:** ❌ confirmed - Alternate MICR Indicator Y (alternate RAW TOAD format, p.243 and p.245) is sent with TAC-format MICR data (T...A...C..., p.242).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.242 (12-25)**, 12.9 Check Data Segment: "Full MICR Line – TAC Format -  Example T999999999A999999999999999999C999999" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=242>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.243 (12-26)**, 12.9 Check Data Segment: "Merchants who want support for the RAW MICR format should send Alternate MICR Indicator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=243>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.245 (12-28)**, 12.9 Check Data Segment: "Value ‘Y’ - Indicates that the Alternate MICR format is being sent from the terminal." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=245>)

</td>
<td align="left" valign="top">

**Worked example - TC-005455** (BR13_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005455.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005455.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054551",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Check Data Segment → AlternateMICRIND**<br>• **Actual** = `Y` ❌<br>• **Expected** = (empty) for TAC-format MICR data - Y only with RAW TOAD MICR data ✅<br>• **Note**: MICR Data T351042614A377516545789460978C074783 is in TAC format (T...A...C...)<br><br>**Check by hand:** [TD-TC-005455.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005455.json>) → `/ECA~1TeleCheck Service Transaction Request/Check Data Segment/AlternateMICRIND` → [PDF p.242](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=242>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 127 occurrences of D-FLD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Check Data Segment/AlternateMICRIND</code></td><td><code>Y</code></td><td>(empty) for TAC-format MICR data - Y only with RAW TOAD MICR data</td><td>127</td><td>TC-005455, TC-005457, TC-005458, TC-005459, TC-005461, TC-005462, TC-005467, TC-005468, TC-005469, TC-005470, TC-005473, TC-005474, TC-005475, TC-005476, TC-005476 (step 2), TC-005477, TC-005481, TC-005483, TC-005484, TC-005485, TC-005486, TC-005490, TC-005491, TC-005492, TC-005494, TC-005495, TC-005496, TC-005498, TC-005499, TC-005504, TC-005505, TC-005506, TC-005509, TC-005510, TC-005510 (step 2), TC-005511, TC-005514, TC-005515, TC-005517, TC-005518, TC-005520, TC-005521, TC-005522, TC-005524, TC-005525, TC-005530, TC-005531, TC-005532, TC-005535, TC-005536, TC-005537, TC-005537 (step 2), TC-005538, TC-005541, TC-005542, TC-005544, TC-005545, TC-005547, TC-005548, TC-005549, TC-005551, TC-005552, TC-005557, TC-005558, TC-005559, TC-005562, TC-005563, TC-005563 (step 2), TC-005564, TC-005567, TC-005568, TC-005570, TC-005571, TC-005572, TC-005572 (step 2), TC-005573, TC-005573 (step 2), TC-005574, TC-005574 (step 2), TC-005575, TC-005575 (step 2), TC-005576, TC-005577, TC-005577 (step 2), TC-005579, TC-005580, TC-005580 (step 2), TC-005581, TC-005581 (step 2), TC-005582, TC-005582 (step 2), TC-005583, TC-005583 (step 2), TC-005584, TC-005585, TC-005585 (step 2), TC-005586, TC-005587, TC-005588, TC-005588 (step 2), TC-005589, TC-005589 (step 2), TC-005590, TC-005590 (step 2), TC-005591, TC-005591 (step 2), TC-005592, TC-005593, TC-005593 (step 2), TC-005594, TC-005595, TC-005596, TC-005596 (step 2), TC-005597, TC-005597 (step 2), TC-005598, TC-005598 (step 2), TC-005599, TC-005599 (step 2), TC-005600, TC-005601, TC-005601 (step 2), TC-005602, TC-005603, TC-005604, TC-005605, TC-005606</td></tr></tbody></table>

</details>

---

## Defect 8: Manually entered check lacks the driver's license data its check processor requires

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

**25 test cases · 31 test data files** (20 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-005518**<br>**Test case IDs:** TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005536..TC-005538, TC-005541..TC-005542, TC-005544, TC-005587..TC-005594, TC-005603, TC-005605<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-005518** (BR13_TS3_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005520 (BR13_TS3_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005521 (BR13_TS3_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005522 (BR13_TS3_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005524 (BR13_TS3_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005525 (BR13_TS3_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005530 (BR13_TS3_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005531 (BR13_TS3_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005532 (BR13_TS3_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005536 (BR13_TS3_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005537 (BR13_TS3_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005538 (BR13_TS3_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005541 (BR13_TS3_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005542 (BR13_TS3_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005544 (BR13_TS3_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005587 (BR13_TS7_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005588 (BR13_TS7_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005589 (BR13_TS7_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005590 (BR13_TS7_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005591 (BR13_TS7_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005592 (BR13_TS7_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005593 (BR13_TS7_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005594 (BR13_TS7_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005603 (BR13_TS7_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005605 (BR13_TS43_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-011` · Medium

</td>
<td align="left" valign="top">

**For manual check entry, Certegy requires driver's license, alphabetical State Code and date of birth; ECA/TeleCheck requires driver's license and State Code.**<br><br>**Why this is a defect:** 2026-5 section 10.8.1.2 lists these identification fields as required by the named check processors when manual data entry is used.<br><br>**Effect:** The check processor cannot identify the check writer, so the manual check test does not send a processable request.<br><br>**Fix:** Populate Driver's License, State Code (and Date of Birth for Certegy) in the Check Data Segment for manual entries.<br><br>**Review:** ❌ confirmed - Manually entered Certegy and ECA/TeleCheck checks omit the driver's license, State Code (and date of birth for Certegy) that p.132 requires.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "The following check processor requires driver’s license data, the alphabetical State Code (See Appendix D, Valid State Codes), and date of birth for check processing when manual data entry is used:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "Certegy (Formerly Telecredit)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "The following check processors require driver’s license data and the alphabetical State Code (See Appendix D, Valid State Codes), for check processing when manual data entry is used:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)

</td>
<td align="left" valign="top">

**Worked example - TC-005518** (BR13_TS3_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005518.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005518.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "118",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "361178400073586348982394",
      "CardDiscretionaryBlockData": "0630",
      "EncryptedPINBlockData": "0CE32A242C579C337E480F12B5B962B20706",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "055181",
      "ApprovalNumber": "JBWW7V",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T871205518A227206542185957302C480029",
      "DriversLicense": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the driver's license number - required by ECA/TeleCheck service for manual check entry  [D-PRS-011]
      "StateCode": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the alphabetical State Code (Appendix D) - required by ECA/TeleCheck service for manual check entry  [D-PRS-011]
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0826325443",
      "CustomerLastName": "FUY6VI69VEO8AH3CHA4JXRMU",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "7415024941",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "O9O3UMSHL49JADT1I172DTC4A",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Check Data Segment → DriversLicense**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the driver's license number - required by ECA/TeleCheck service for manual check entry ✅<br>• **Note**: POS Entry Mode 011 (manual entry)<br><br>**Check by hand:** [TD-TC-005518.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005518.json>) → `/ECA~1TeleCheck Service Transaction Request/Check Data Segment/DriversLicense` → [PDF p.132](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 62 occurrences of D-PRS-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Check Data Segment/DriversLicense</code></td><td><code>(empty)</code></td><td>the driver's license number - required by ECA/TeleCheck service for manual check entry</td><td>31</td><td>TC-005518, TC-005520, TC-005521, TC-005522, TC-005524, TC-005525, TC-005530, TC-005531, TC-005532, TC-005536, TC-005537, TC-005537 (step 2), TC-005538, TC-005541, TC-005542, TC-005544, TC-005587, TC-005588, TC-005588 (step 2), TC-005589, TC-005589 (step 2), TC-005590, TC-005590 (step 2), TC-005591, TC-005591 (step 2), TC-005592, TC-005593, TC-005593 (step 2), TC-005594, TC-005603, TC-005605</td></tr><tr><td>2</td><td><code>/ECA~1TeleCheck Service Transaction Request/Check Data Segment/StateCode</code></td><td><code>(empty)</code></td><td>the alphabetical State Code (Appendix D) - required by ECA/TeleCheck service for manual check entry</td><td>31</td><td>TC-005518, TC-005520, TC-005521, TC-005522, TC-005524, TC-005525, TC-005530, TC-005531, TC-005532, TC-005536, TC-005537, TC-005537 (step 2), TC-005538, TC-005541, TC-005542, TC-005544, TC-005587, TC-005588, TC-005588 (step 2), TC-005589, TC-005589 (step 2), TC-005590, TC-005590 (step 2), TC-005591, TC-005591 (step 2), TC-005592, TC-005593, TC-005593 (step 2), TC-005594, TC-005603, TC-005605</td></tr></tbody></table>

</details>

---

## Defect 9: Manually keyed check is sent without its Check Number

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

**25 test cases · 31 test data files** (20 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-005518**<br>**Test case IDs:** TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005536..TC-005538, TC-005541..TC-005542, TC-005544, TC-005587..TC-005594, TC-005603, TC-005605<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-005518** (BR13_TS3_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-005520 (BR13_TS3_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-005521 (BR13_TS3_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-005522 (BR13_TS3_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-005524 (BR13_TS3_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005525 (BR13_TS3_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-005530 (BR13_TS3_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-005531 (BR13_TS3_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-005532 (BR13_TS3_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-005536 (BR13_TS3_TC11) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-005537 (BR13_TS3_TC12) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-005538 (BR13_TS3_TC13) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005541 (BR13_TS3_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-005542 (BR13_TS3_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005544 (BR13_TS3_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-005587 (BR13_TS7_TC2) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-005588 (BR13_TS7_TC3) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-005589 (BR13_TS7_TC4) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-005590 (BR13_TS7_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-005591 (BR13_TS7_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005592 (BR13_TS7_TC7) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-005593 (BR13_TS7_TC8) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-005594 (BR13_TS7_TC9) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-005603 (BR13_TS7_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-005605 (BR13_TS43_TC1) - BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-010` · Medium

</td>
<td align="left" valign="top">

**When check data is keyed (PAN Entry Mode 01), Field 8 Check Number is required.**<br><br>**Why this is a defect:** 2026-5 marks Check Number as required for manually keyed check data.<br><br>**Effect:** The check cannot be identified by the check service, so the keyed check test does not exercise a valid request.<br><br>**Fix:** Send the check number (up to 8 characters) on manually keyed check requests.<br><br>**Review:** ❌ confirmed - Manually keyed checks (PAN Entry Mode 01) are sent without Check Number, which p.244 requires for manually keyed check data.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.244 (12-27)**, 12.9 Check Data Segment: "Identifies the check number.  Required for manually keyed check data." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=244>)

</td>
<td align="left" valign="top">

**Worked example - TC-005518** (BR13_TS3_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005518.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005518.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "118",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "361178400073586348982394",
      "CardDiscretionaryBlockData": "0630",
      "EncryptedPINBlockData": "0CE32A242C579C337E480F12B5B962B20706",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "055181",
      "ApprovalNumber": "JBWW7V",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T871205518A227206542185957302C480029",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the check number (up to 8 characters; required for manually keyed check data)  [D-PRS-010]
      "CustomerPhoneNumber": "0826325443",
      "CustomerLastName": "FUY6VI69VEO8AH3CHA4JXRMU",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "7415024941",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "O9O3UMSHL49JADT1I172DTC4A",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Check Data Segment → CheckNumber**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the check number (up to 8 characters; required for manually keyed check data) ✅<br>• **Note**: POS Entry Mode 011 (manual/keyed)<br><br>**Check by hand:** [TD-TC-005518.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005518.json>) → `/ECA~1TeleCheck Service Transaction Request/Check Data Segment/CheckNumber` → [PDF p.244](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=244>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 31 occurrences of D-PRS-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Check Data Segment/CheckNumber</code></td><td><code>(empty)</code></td><td>the check number (up to 8 characters; required for manually keyed check data)</td><td>31</td><td>TC-005518, TC-005520, TC-005521, TC-005522, TC-005524, TC-005525, TC-005530, TC-005531, TC-005532, TC-005536, TC-005537, TC-005537 (step 2), TC-005538, TC-005541, TC-005542, TC-005544, TC-005587, TC-005588, TC-005588 (step 2), TC-005589, TC-005589 (step 2), TC-005590, TC-005590 (step 2), TC-005591, TC-005591 (step 2), TC-005592, TC-005593, TC-005593 (step 2), TC-005594, TC-005603, TC-005605</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-005461**<br>**Test case IDs:** TC-005461, TC-005498, TC-005524, TC-005551<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005461** (BR13_TS1_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-005498 (BR13_TS2_TC6) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005524 (BR13_TS3_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-005551 (BR13_TS4_TC5) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-005461** (BR13_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005461.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005461.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054611",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
          "VariableInformation": "03794155"  // ❌ ACTUAL "03794155" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `03794155` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '03794155' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-005461.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005461.json>) → `/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>03794155</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005461</td></tr><tr><td>2</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>21201174</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005551</td></tr><tr><td>3</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>22777289</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005498</td></tr><tr><td>4</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>46029368</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-005524</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `requires_review` 4<br>**Example:** **TC-005481**<br>**Test case IDs:** TC-005481, TC-005515, TC-005542, TC-005568<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-005481** (BR13_TS1_TC16) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-005515 (BR13_TS2_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005542 (BR13_TS3_TC15) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-005568 (BR13_TS4_TC14) - BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-005481** (BR13_TS1_TC16) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - purchase - ECA/TeleCheck Service Transaction Request** ([TD-TC-005481.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005481.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "046"
      },
      "AccountNumber": "545150668703239876567751",
      "CardDiscretionaryBlockData": "744336180522347612406510875057291290204476887684659",
      "EncryptedPINBlockData": "A1217F0B1250CE433DC76DC1C447AEDBD530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054811",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T351042614A377516545789460978C074783",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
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
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-005481.json](<../../../Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005481.json>) → `/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/ECA~1TeleCheck Service Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-005481, TC-005515, TC-005542, TC-005568</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 7 candidate(s) not reported: intended violation of a negative test class<br>• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011455Z` · 2026-12-13 01:14 UTC
