# Full-run-11_Dec - paypoint_check (BR53 BUYPASS ATL105 PayPoint Check): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/paypoint_check](<../../../Full-run-11_Dec/paypoint_check>) - BR `paypoint_check` (BR53 BUYPASS ATL105 PayPoint Check, build `full-atl105-b367ac8ffb`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

105 TCs (92 positive / 13 negative; 32 multi-step) · 141 test data files · 60 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 105; **status_reasons:** `pending_sme` 105 · `needs_client_input` 68 · `requires_review` 104 (of 105 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 105 of these test cases (status_reasons: `pending_sme` 105 · `needs_client_input` 68 · `requires_review` 104).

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

Rules on 100%: 141/141 test data files and 105/105 test cases evaluated by 142 rules; AI review: 37/37 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**14 defects** (13 test data · 1 test design · 0 BR / scenario) in 105 test cases and 141 test data files; High 8 · Medium 6 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>2</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>103</td><td>127</td></tr>
<tr><td>3</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>55</td><td>67</td></tr>
<tr><td>4</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>65</td><td>65</td></tr>
<tr><td>5</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-PRG-015</code> Transaction type not supported for check processing (Purchase only)</td><td>Test design defect</td><td>High</td><td>32</td><td>0</td></tr>
<tr><td>9</td><td><code>D-FLD-009</code> Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format</td><td>Test data defect</td><td>Medium</td><td>102</td><td>126</td></tr>
<tr><td>10</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>38</td><td>38</td></tr>
<tr><td>11</td><td><code>D-PRS-010</code> Manually keyed check is sent without its Check Number</td><td>Test data defect</td><td>Medium</td><td>25</td><td>31</td></tr>
<tr><td>12</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>13</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>14</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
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

**105 test cases · 129 test data files** (92 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 68 · `requires_review` 104<br>**Example:** **TC-015561**<br>**Test case IDs:** TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669..TC-015676, TC-015678..TC-015703<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-015561** (BR53_TS1_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015563 (BR53_TS1_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015564 (BR53_TS1_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015565 (BR53_TS1_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015567 (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015568 (BR53_TS1_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015573 (BR53_TS1_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015574 (BR53_TS1_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015575 (BR53_TS1_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015576 (BR53_TS1_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015577 (BR53_TS1_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-015578 (BR53_TS1_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015579 (BR53_TS1_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015580 (BR53_TS1_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015581 (BR53_TS1_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015585 (BR53_TS1_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015587 (BR53_TS1_TC17) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015588 (BR53_TS1_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015589 (BR53_TS1_TC19) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015590 (BR53_TS1_TC20) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-015591 (BR53_TS1_TC21) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-015592 (BR53_TS1_TC22) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-015593 (BR53_TS1_TC23) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-015594 (BR53_TS1_TC24) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-015595 (BR53_TS1_TC25) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015596 (BR53_TS2_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015598 (BR53_TS2_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015599 (BR53_TS2_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015600 (BR53_TS2_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015602 (BR53_TS2_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015603 (BR53_TS2_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015608 (BR53_TS2_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015609 (BR53_TS2_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015610 (BR53_TS2_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015611 (BR53_TS2_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015612 (BR53_TS2_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015613 (BR53_TS2_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015616 (BR53_TS2_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015617 (BR53_TS2_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015619 (BR53_TS2_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015620 (BR53_TS3_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015622 (BR53_TS3_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015623 (BR53_TS3_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015624 (BR53_TS3_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015626 (BR53_TS3_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015627 (BR53_TS3_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015632 (BR53_TS3_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015633 (BR53_TS3_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015634 (BR53_TS3_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015635 (BR53_TS3_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015636 (BR53_TS3_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015637 (BR53_TS3_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015638 (BR53_TS3_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015641 (BR53_TS3_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015642 (BR53_TS3_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015644 (BR53_TS3_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015645 (BR53_TS4_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015647 (BR53_TS4_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015648 (BR53_TS4_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015649 (BR53_TS4_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015651 (BR53_TS4_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015652 (BR53_TS4_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015657 (BR53_TS4_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015658 (BR53_TS4_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015659 (BR53_TS4_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015660 (BR53_TS4_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015661 (BR53_TS4_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015662 (BR53_TS4_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015663 (BR53_TS4_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015666 (BR53_TS4_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015667 (BR53_TS4_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015669 (BR53_TS4_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015670 (BR53_TS5_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-015671 (BR53_TS5_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015672 (BR53_TS5_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015673 (BR53_TS5_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015674 (BR53_TS5_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015675 (BR53_TS5_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015676 (BR53_TS5_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015678 (BR53_TS6_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-015679 (BR53_TS6_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015680 (BR53_TS6_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015681 (BR53_TS6_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015682 (BR53_TS6_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015683 (BR53_TS6_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015684 (BR53_TS6_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015685 (BR53_TS6_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015686 (BR53_TS7_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-015687 (BR53_TS7_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015688 (BR53_TS7_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015689 (BR53_TS7_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015690 (BR53_TS7_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015691 (BR53_TS7_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015692 (BR53_TS7_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015693 (BR53_TS7_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015694 (BR53_TS8_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-015695 (BR53_TS8_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015696 (BR53_TS8_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015697 (BR53_TS8_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015698 (BR53_TS8_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015699 (BR53_TS8_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015700 (BR53_TS8_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015701 (BR53_TS8_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015702 (BR53_TS7_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-015703 (BR53_TS43_TC1) - BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-009` · High

</td>
<td align="left" valign="top">

**In a check transaction the Account Number holds the MICR data (up to 23 bytes) or, where the service requires it, the driver's license number.**<br><br>**Why this is a defect:** 2026-5 states that all MICR data up to 23 bytes is included in Account Number and that MICR Data is also included in Account Number of Segment 100.<br><br>**Effect:** The host verifies the check against a number unrelated to the MICR line, so the check authorization cannot be performed as designed.<br><br>**Fix:** Put the check's MICR data (first 23 bytes) - or the driver's license number where the service requires it - in Account Number.<br><br>**Review:** ❌ confirmed - The check Account Number is a 24-digit number unrelated to the MICR data, while p.366 and p.441 require the MICR data (or the driver's license) in Account Number.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.366 (13-26)**, 13.2 Element 2 Account Number: "All MICR data (scanned or manually entered) up to 23 bytes are included in this field." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=366>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.441 (13-101)**, 13.2 Element 122 MICR Data: "MICR Data is also included in Account Number (Element No. 2) of the Standard Message Data Segment (Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=441>)

</td>
<td align="left" valign="top">

**Worked example - TC-015561** (BR53_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",  // ❌ ACTUAL "851608325831525139442436" → ✅ EXPECTED: the check's MICR data (first 23 bytes: T611509309A971771454766) or the driver's license number  [D-PRS-009]
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155611",
      "ApprovalNumber": "UKCKZG",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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

**What is wrong:** Step 1 **Standard Message Data Segment → AccountNumber**<br>• **Actual** = `851608325831525139442436` ❌<br>• **Expected** = the check's MICR data (first 23 bytes: T611509309A971771454766) or the driver's license number ✅<br>• **Note**: MICR Data of Segment 110: T611509309A971771454766653298C433842<br><br>**Check by hand:** [TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>) → `/Financial Transaction Request/Standard Message Data Segment/AccountNumber` → [PDF p.366](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=366>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 129 occurrences of D-PRS-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>021360595502045811087418</code></td><td>the check's MICR data (first 23 bytes: T283733630A793686277089) or the driver's license number</td><td>1</td><td>TC-015635</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>043578673345236088075557</code></td><td>the check's MICR data (first 23 bytes: T137687559A467228296448) or the driver's license number</td><td>2</td><td>TC-015696, TC-015696 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>083463666026934839135792</code></td><td>the check's MICR data (first 23 bytes: T257719441A787928222935) or the driver's license number</td><td>1</td><td>TC-015637 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>090667164365704772478435</code></td><td>the check's MICR data (first 23 bytes: T054561554A406286238356) or the driver's license number</td><td>2</td><td>TC-015672, TC-015672 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>092816679632901147475009</code></td><td>the check's MICR data (first 23 bytes: T296062288A845214879100) or the driver's license number</td><td>2</td><td>TC-015694, TC-015701</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>095041768583562181560230</code></td><td>the check's MICR data (first 23 bytes: T001477996A308390487695) or the driver's license number</td><td>2</td><td>TC-015676, TC-015676 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>101555884733676104212794</code></td><td>the check's MICR data (first 23 bytes: T018076310A685060261073) or the driver's license number</td><td>2</td><td>TC-015678, TC-015685</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>118216006642036857251412</code></td><td>the check's MICR data (first 23 bytes: T340592918A088012582950) or the driver's license number</td><td>1</td><td>TC-015594</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>125012395842756056003212</code></td><td>the check's MICR data (first 23 bytes: T027874737A055887166090) or the driver's license number</td><td>1</td><td>TC-015670</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>133133884641921063053755</code></td><td>the check's MICR data (first 23 bytes: T136754775A596793588340) or the driver's license number</td><td>2</td><td>TC-015684, TC-015684 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>134440412194349046373824</code></td><td>the check's MICR data (first 23 bytes: T804993984A322453042072) or the driver's license number</td><td>1</td><td>TC-015662 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>160665524132332570672429</code></td><td>the check's MICR data (first 23 bytes: RURXM6CFHGSMGKV35GOMKEC) or the driver's license number</td><td>1</td><td>TC-015592</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>206289946507163146857571</code></td><td>the check's MICR data (first 23 bytes: T621616933A132307109148) or the driver's license number</td><td>1</td><td>TC-015703</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>207013271241645964901346</code></td><td>the check's MICR data (first 23 bytes: T208465446A662464328715) or the driver's license number</td><td>2</td><td>TC-015671, TC-015671 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>218888284528255916891456</code></td><td>the check's MICR data (first 23 bytes: T850940345A449122908054) or the driver's license number</td><td>2</td><td>TC-015682, TC-015682 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>273630989271141040461921</code></td><td>the check's MICR data (first 23 bytes: T243261970A291727538549) or the driver's license number</td><td>1</td><td>TC-015699</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>278175353053641556084981</code></td><td>the check's MICR data (first 23 bytes: T879828528A909015888588) or the driver's license number</td><td>1</td><td>TC-015612</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>295866411217132589938644</code></td><td>the check's MICR data (first 23 bytes: T188182473A422563932770) or the driver's license number</td><td>2</td><td>TC-015673, TC-015673 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>332713721428174809021107</code></td><td>the check's MICR data (first 23 bytes: T361374124A187631129752) or the driver's license number</td><td>1</td><td>TC-015590</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>360842599585406999620837</code></td><td>the check's MICR data (first 23 bytes: T328533986A366046619387) or the driver's license number</td><td>2</td><td>TC-015680, TC-015680 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>367681468439355489317020</code></td><td>the check's MICR data (first 23 bytes: T791184733A298698089253) or the driver's license number</td><td>13</td><td>TC-015645, TC-015647, TC-015648, TC-015649, TC-015651, TC-015652, TC-015657, TC-015658, TC-015659, TC-015661, TC-015666, TC-015667, TC-015669</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>377957122007001581516736</code></td><td>the check's MICR data (first 23 bytes: T322991756A666309418844) or the driver's license number</td><td>1</td><td>TC-015702</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>392139168736008197554480</code></td><td>the check's MICR data (first 23 bytes: T599113092A612301761585) or the driver's license number</td><td>2</td><td>TC-015686, TC-015693</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>399142108441728582121728</code></td><td>the check's MICR data (first 23 bytes: T886779906A817952305913) or the driver's license number</td><td>2</td><td>TC-015690, TC-015690 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>448218543498719469450597</code></td><td>the check's MICR data (first 23 bytes: RURXM6CFHGSMGKV35GOMKEC) or the driver's license number</td><td>1</td><td>TC-015593</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>467239904325376438506559</code></td><td>the check's MICR data (first 23 bytes: T783845973A611856844553) or the driver's license number</td><td>2</td><td>TC-015679, TC-015679 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>474953904223633884797094</code></td><td>the check's MICR data (first 23 bytes: T879828528A909015888588) or the driver's license number</td><td>1</td><td>TC-015612 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>514314350152147354805445</code></td><td>the check's MICR data (first 23 bytes: T323535177A467351841813) or the driver's license number</td><td>1</td><td>TC-015611</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>516235617466669349571613</code></td><td>the check's MICR data (first 23 bytes: T804993984A322453042072) or the driver's license number</td><td>1</td><td>TC-015662</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>521466190500087087500829</code></td><td>the check's MICR data (first 23 bytes: T840395249A987710735021) or the driver's license number</td><td>1</td><td>TC-015638</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>526883922229197488626305</code></td><td>the check's MICR data (first 23 bytes: T658101673A122206073779) or the driver's license number</td><td>2</td><td>TC-015697, TC-015697 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>552170633374136125124689</code></td><td>the check's MICR data (first 23 bytes: T497941526A149716711979) or the driver's license number</td><td>1</td><td>TC-015660</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>590887505214516363457898</code></td><td>the check's MICR data (first 23 bytes: T564082002A654763811686) or the driver's license number</td><td>1</td><td>TC-015581</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>606925079713244314037626</code></td><td>the check's MICR data (first 23 bytes: T767122841A419700749363) or the driver's license number</td><td>2</td><td>TC-015692, TC-015692 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>628343002386361692581321</code></td><td>the check's MICR data (first 23 bytes: T257719441A787928222935) or the driver's license number</td><td>1</td><td>TC-015637</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>638452373749595137939917</code></td><td>the check's MICR data (first 23 bytes: T287227399A822511262109) or the driver's license number</td><td>2</td><td>TC-015687, TC-015687 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>652603291790145263442969</code></td><td>the check's MICR data (first 23 bytes: T180271267A988303044992) or the driver's license number</td><td>1</td><td>TC-015577</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>680718348699554348401068</code></td><td>the check's MICR data (first 23 bytes: T666712686A638929689593) or the driver's license number</td><td>2</td><td>TC-015681, TC-015681 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>688631438401528819437076</code></td><td>the check's MICR data (first 23 bytes: T227589715A311987416008) or the driver's license number</td><td>2</td><td>TC-015688, TC-015688 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>697143003836321267121272</code></td><td>the check's MICR data (first 23 bytes: T560893501A805753967663) or the driver's license number</td><td>2</td><td>TC-015695, TC-015695 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>700938515732113346332296</code></td><td>the check's MICR data (first 23 bytes: T916524564A927807564613) or the driver's license number</td><td>2</td><td>TC-015698, TC-015698 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>716539042403096904685725</code></td><td>the check's MICR data (first 23 bytes: T807278475A367678592596) or the driver's license number</td><td>1</td><td>TC-015595</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>747762870576781107581388</code></td><td>the check's MICR data (first 23 bytes: T604746091A645304319670) or the driver's license number</td><td>2</td><td>TC-015700, TC-015700 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>754204834121059791261209</code></td><td>the check's MICR data (first 23 bytes: T015071342A299492925796) or the driver's license number</td><td>12</td><td>TC-015596, TC-015598, TC-015599, TC-015600, TC-015602, TC-015603, TC-015608, TC-015609, TC-015610, TC-015616, TC-015617, TC-015619</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>767001626336406227770195</code></td><td>the check's MICR data (first 23 bytes: T206670934A256169254113) or the driver's license number</td><td>1</td><td>TC-015580 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>777457290012758905734795</code></td><td>the check's MICR data (first 23 bytes: T914656148A612941022344) or the driver's license number</td><td>1</td><td>TC-015613</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>777502341380518256614159</code></td><td>the check's MICR data (first 23 bytes: T498430148A340689754594) or the driver's license number</td><td>1</td><td>TC-015663</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>789240388456765026698404</code></td><td>the check's MICR data (first 23 bytes: T533463495A051693164966) or the driver's license number</td><td>1</td><td>TC-015588</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>789802020637802731018448</code></td><td>the check's MICR data (first 23 bytes: T063772534A119392355109) or the driver's license number</td><td>13</td><td>TC-015620, TC-015622, TC-015623, TC-015624, TC-015626, TC-015627, TC-015632, TC-015633, TC-015634, TC-015636, TC-015641, TC-015642, TC-015644</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>806729789338541554745484</code></td><td>the check's MICR data (first 23 bytes: T263802418A256379034148) or the driver's license number</td><td>2</td><td>TC-015674, TC-015674 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>811002084245231785243307</code></td><td>the check's MICR data (first 23 bytes: T814660597A159812995690) or the driver's license number</td><td>1</td><td>TC-015683</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>848210806726065435892027</code></td><td>the check's MICR data (first 23 bytes: T361174654A292985510190) or the driver's license number</td><td>1</td><td>TC-015589</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>851608325831525139442436</code></td><td>the check's MICR data (first 23 bytes: T611509309A971771454766) or the driver's license number</td><td>14</td><td>TC-015561, TC-015563, TC-015564, TC-015565, TC-015567, TC-015568, TC-015573, TC-015574, TC-015575, TC-015576, TC-015578, TC-015579, TC-015585, TC-015587</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>897644644705632346303706</code></td><td>the check's MICR data (first 23 bytes: T058498161A824047699687) or the driver's license number</td><td>1</td><td>TC-015691</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>903153493832429355748647</code></td><td>the check's MICR data (first 23 bytes: RURXM6CFHGSMGKV35GOMKEC) or the driver's license number</td><td>1</td><td>TC-015591</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>915007251511500466890435</code></td><td>the check's MICR data (first 23 bytes: T360639938A759513059759) or the driver's license number</td><td>2</td><td>TC-015689, TC-015689 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>937562145687795025471588</code></td><td>the check's MICR data (first 23 bytes: T206670934A256169254113) or the driver's license number</td><td>1</td><td>TC-015580</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/AccountNumber</code></td><td><code>946932461884052981620473</code></td><td>the check's MICR data (first 23 bytes: T933902440A324556394415) or the driver's license number</td><td>1</td><td>TC-015675</td></tr></tbody></table>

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

**103 test cases · 127 test data files** (92 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 103 · `needs_client_input` 67 · `requires_review` 103<br>**Example:** **TC-015561**<br>**Test case IDs:** TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669..TC-015676, TC-015678..TC-015701<br>

<details><summary>All 103 test cases (ID - name)</summary>

• **TC-015561** (BR53_TS1_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015563 (BR53_TS1_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015564 (BR53_TS1_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015565 (BR53_TS1_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015567 (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015568 (BR53_TS1_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015573 (BR53_TS1_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015574 (BR53_TS1_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015575 (BR53_TS1_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015576 (BR53_TS1_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015577 (BR53_TS1_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-015578 (BR53_TS1_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015579 (BR53_TS1_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015580 (BR53_TS1_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015581 (BR53_TS1_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015585 (BR53_TS1_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015587 (BR53_TS1_TC17) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015588 (BR53_TS1_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015589 (BR53_TS1_TC19) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015590 (BR53_TS1_TC20) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-015591 (BR53_TS1_TC21) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-015592 (BR53_TS1_TC22) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-015593 (BR53_TS1_TC23) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-015594 (BR53_TS1_TC24) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-015595 (BR53_TS1_TC25) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015596 (BR53_TS2_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015598 (BR53_TS2_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015599 (BR53_TS2_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015600 (BR53_TS2_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015602 (BR53_TS2_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015603 (BR53_TS2_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015608 (BR53_TS2_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015609 (BR53_TS2_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015610 (BR53_TS2_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015611 (BR53_TS2_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015612 (BR53_TS2_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015613 (BR53_TS2_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015616 (BR53_TS2_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015617 (BR53_TS2_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015619 (BR53_TS2_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015620 (BR53_TS3_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015622 (BR53_TS3_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015623 (BR53_TS3_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015624 (BR53_TS3_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015626 (BR53_TS3_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015627 (BR53_TS3_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015632 (BR53_TS3_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015633 (BR53_TS3_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015634 (BR53_TS3_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015635 (BR53_TS3_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015636 (BR53_TS3_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015637 (BR53_TS3_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015638 (BR53_TS3_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015641 (BR53_TS3_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015642 (BR53_TS3_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015644 (BR53_TS3_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015645 (BR53_TS4_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015647 (BR53_TS4_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015648 (BR53_TS4_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015649 (BR53_TS4_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015651 (BR53_TS4_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015652 (BR53_TS4_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015657 (BR53_TS4_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015658 (BR53_TS4_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015659 (BR53_TS4_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015660 (BR53_TS4_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015661 (BR53_TS4_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015662 (BR53_TS4_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015663 (BR53_TS4_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015666 (BR53_TS4_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015667 (BR53_TS4_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015669 (BR53_TS4_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015670 (BR53_TS5_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-015671 (BR53_TS5_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015672 (BR53_TS5_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015673 (BR53_TS5_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015674 (BR53_TS5_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015675 (BR53_TS5_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015676 (BR53_TS5_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015678 (BR53_TS6_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-015679 (BR53_TS6_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015680 (BR53_TS6_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015681 (BR53_TS6_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015682 (BR53_TS6_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015683 (BR53_TS6_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015684 (BR53_TS6_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015685 (BR53_TS6_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015686 (BR53_TS7_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-015687 (BR53_TS7_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015688 (BR53_TS7_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015689 (BR53_TS7_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015690 (BR53_TS7_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015691 (BR53_TS7_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015692 (BR53_TS7_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015693 (BR53_TS7_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015694 (BR53_TS8_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-015695 (BR53_TS8_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015696 (BR53_TS8_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015697 (BR53_TS8_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015698 (BR53_TS8_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015699 (BR53_TS8_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015700 (BR53_TS8_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015701 (BR53_TS8_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-015561** (BR53_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",  // ❌ ACTUAL "165" → ✅ EXPECTED: 183  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155611",
      "ApprovalNumber": "UKCKZG",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 127 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-015637 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>29</td><td>TC-015620, TC-015622, TC-015623, TC-015624, TC-015626, TC-015627, TC-015632, TC-015633, TC-015634, TC-015635, TC-015636, TC-015637, TC-015638, TC-015641, TC-015642, TC-015644, TC-015686, TC-015687, TC-015687 (step 2), TC-015688, TC-015688 (step 2), TC-015689, TC-015689 (step 2), TC-015690, TC-015690 (step 2), TC-015691, TC-015692, TC-015692 (step 2), TC-015693</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-015580 (step 2), TC-015612 (step 2), TC-015662 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>94</td><td>TC-015561, TC-015563, TC-015564, TC-015565, TC-015567, TC-015568, TC-015573, TC-015574, TC-015575, TC-015576, TC-015577, TC-015578, TC-015579, TC-015580, TC-015581, TC-015585, TC-015587, TC-015588, TC-015589, TC-015590, TC-015591, TC-015592, TC-015593, TC-015594, TC-015595, TC-015596, TC-015598, TC-015599, TC-015600, TC-015602, TC-015603, TC-015608, TC-015609, TC-015610, TC-015611, TC-015612, TC-015613, TC-015616, TC-015617, TC-015619, TC-015645, TC-015647, TC-015648, TC-015649, TC-015651, TC-015652, TC-015657, TC-015658, TC-015659, TC-015660, TC-015661, TC-015662, TC-015663, TC-015666, TC-015667, TC-015669, TC-015670, TC-015671, TC-015671 (step 2), TC-015672, TC-015672 (step 2), TC-015673, TC-015673 (step 2), TC-015674, TC-015674 (step 2), TC-015675, TC-015676, TC-015676 (step 2), TC-015678, TC-015679, TC-015679 (step 2), TC-015680, TC-015680 (step 2), TC-015681, TC-015681 (step 2), TC-015682, TC-015682 (step 2), TC-015683, TC-015684, TC-015684 (step 2), TC-015685, TC-015694, TC-015695, TC-015695 (step 2), TC-015696, TC-015696 (step 2), TC-015697, TC-015697 (step 2), TC-015698, TC-015698 (step 2), TC-015699, TC-015700, TC-015700 (step 2), TC-015701</td></tr></tbody></table>

</details>

---

## Defect 3: Track 2 data is longer than 37 characters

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

**55 test cases · 67 test data files** (50 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 29 · `requires_review` 55<br>**Example:** **TC-015561**<br>**Test case IDs:** TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619, TC-015670..TC-015676, TC-015678..TC-015685<br>

<details><summary>All 55 test cases (ID - name)</summary>

• **TC-015561** (BR53_TS1_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015563 (BR53_TS1_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015564 (BR53_TS1_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015565 (BR53_TS1_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015567 (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015568 (BR53_TS1_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015573 (BR53_TS1_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015574 (BR53_TS1_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015575 (BR53_TS1_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015576 (BR53_TS1_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015577 (BR53_TS1_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-015578 (BR53_TS1_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015579 (BR53_TS1_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015580 (BR53_TS1_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015581 (BR53_TS1_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015585 (BR53_TS1_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015587 (BR53_TS1_TC17) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015588 (BR53_TS1_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015589 (BR53_TS1_TC19) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015590 (BR53_TS1_TC20) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-015591 (BR53_TS1_TC21) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-015592 (BR53_TS1_TC22) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-015593 (BR53_TS1_TC23) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-015594 (BR53_TS1_TC24) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-015595 (BR53_TS1_TC25) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015596 (BR53_TS2_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015598 (BR53_TS2_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015599 (BR53_TS2_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015600 (BR53_TS2_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015602 (BR53_TS2_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015603 (BR53_TS2_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015608 (BR53_TS2_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015609 (BR53_TS2_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015610 (BR53_TS2_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015611 (BR53_TS2_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015612 (BR53_TS2_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015613 (BR53_TS2_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015616 (BR53_TS2_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015617 (BR53_TS2_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015619 (BR53_TS2_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015670 (BR53_TS5_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-015671 (BR53_TS5_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015672 (BR53_TS5_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015673 (BR53_TS5_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015674 (BR53_TS5_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015675 (BR53_TS5_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015676 (BR53_TS5_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015678 (BR53_TS6_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-015679 (BR53_TS6_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015680 (BR53_TS6_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015681 (BR53_TS6_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015682 (BR53_TS6_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015683 (BR53_TS6_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015684 (BR53_TS6_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015685 (BR53_TS6_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-015561** (BR53_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",  // ❌ ACTUAL "846555507991336152282399732771332571316577854457363" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155611",
      "ApprovalNumber": "UKCKZG",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `846555507991336152282399732771332571316577854457363` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 67 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>046290148713204363937944619439591046665067520599353</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015671, TC-015671 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>058373199063566169511514013104726436823170871231312</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015594</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>079573458135385333837637050800847020200470548151721</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015612</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>191240714739444912910224798963734729976674727881471</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015590</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>252364258417008904825707132590698422673854323732166</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015588</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>260638295795220019814828375657752155546596473264244</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015580</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>310470801802400717867045206769977273955770894455936</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015675</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>330729807342748019555535556288264180830292860982112</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015591</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>346349956171916755485740828080674458279305325947728</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015595</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>366736196760750912043457801450769551595065262687421</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015676, TC-015676 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>390876283165420067099107357584090802265064487008605</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015672, TC-015672 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>427478828500278167488162947138288395988878507939242</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015684, TC-015684 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>466878825543964255256573474748150867024179739254470</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015673, TC-015673 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>491654378402868752652289738751121336335501443287031</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-015596, TC-015598, TC-015599, TC-015600, TC-015602, TC-015603, TC-015608, TC-015609, TC-015610, TC-015616, TC-015617, TC-015619</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>500648830853493534693777780486230056441114953142174</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015592</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>548964334251154235190097999030623759078141537093047</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015679, TC-015679 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>551309584310579530832341134288247330331747653680870</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015683</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>564007235124243508564415668146170320298178025258127</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015581</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>575672099300073348256376978997292207591849137963993</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015612 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>580367703872464574994500438262647250603971490282290</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015593</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>601561828993830698829256761794905738203931479365894</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015670</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>620173305669158166373076341831176789871729406109186</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015678, TC-015685</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>626642118475051658429444189736883874249932759727713</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015613</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>678687509222670478453060295592639662278687868684713</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015580 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>695531751499633567679466934770069679396785668580865</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015682, TC-015682 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>700396173480082827225803697974288487158035022716994</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015577</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>700685725378455345110446218914361583827198450965363</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015681, TC-015681 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>787242742436261383559390646887343771200557181744407</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015611</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>846555507991336152282399732771332571316577854457363</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-015561, TC-015563, TC-015564, TC-015565, TC-015567, TC-015568, TC-015573, TC-015574, TC-015575, TC-015576, TC-015578, TC-015579, TC-015585, TC-015587</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>859439154197055268631377549938675950246239249076241</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015589</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>882697986982381083794747660764179243401338050560698</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015680, TC-015680 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>951795697154328015369433763566176728378321537945392</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015674, TC-015674 (step 2)</td></tr></tbody></table>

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

**65 test cases · 65 test data files** (61 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 65 · `needs_client_input` 48 · `requires_review` 65<br>**Example:** **TC-015561**<br>**Test case IDs:** TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015588, TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669<br>

<details><summary>All 65 test cases (ID - name)</summary>

• **TC-015561** (BR53_TS1_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015563 (BR53_TS1_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015564 (BR53_TS1_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015565 (BR53_TS1_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015567 (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015568 (BR53_TS1_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015573 (BR53_TS1_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015574 (BR53_TS1_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015575 (BR53_TS1_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015576 (BR53_TS1_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015577 (BR53_TS1_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-015578 (BR53_TS1_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015579 (BR53_TS1_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015580 (BR53_TS1_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015581 (BR53_TS1_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015585 (BR53_TS1_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015587 (BR53_TS1_TC17) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015588 (BR53_TS1_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015596 (BR53_TS2_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015598 (BR53_TS2_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015599 (BR53_TS2_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015600 (BR53_TS2_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015602 (BR53_TS2_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015603 (BR53_TS2_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015608 (BR53_TS2_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015609 (BR53_TS2_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015610 (BR53_TS2_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015611 (BR53_TS2_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015612 (BR53_TS2_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015613 (BR53_TS2_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015616 (BR53_TS2_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015617 (BR53_TS2_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015619 (BR53_TS2_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015620 (BR53_TS3_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015622 (BR53_TS3_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015623 (BR53_TS3_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015624 (BR53_TS3_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015626 (BR53_TS3_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015627 (BR53_TS3_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015632 (BR53_TS3_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015633 (BR53_TS3_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015634 (BR53_TS3_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015635 (BR53_TS3_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015636 (BR53_TS3_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015637 (BR53_TS3_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015638 (BR53_TS3_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015641 (BR53_TS3_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015642 (BR53_TS3_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015644 (BR53_TS3_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015645 (BR53_TS4_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015647 (BR53_TS4_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015648 (BR53_TS4_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015649 (BR53_TS4_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015651 (BR53_TS4_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015652 (BR53_TS4_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015657 (BR53_TS4_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015658 (BR53_TS4_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015659 (BR53_TS4_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015660 (BR53_TS4_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015661 (BR53_TS4_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015662 (BR53_TS4_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015663 (BR53_TS4_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015666 (BR53_TS4_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015667 (BR53_TS4_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015669 (BR53_TS4_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-015561** (BR53_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155611",
      "ApprovalNumber": "UKCKZG",  // ❌ ACTUAL "UKCKZG" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `UKCKZG` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 65 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3KLEBL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015612</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4GEK89</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-015645, TC-015647, TC-015648, TC-015649, TC-015651, TC-015652, TC-015657, TC-015658, TC-015659, TC-015660, TC-015661, TC-015666, TC-015667, TC-015669</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>72QY1R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015638</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>753LRE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015663</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8XEHVT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015581</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9ZG1QO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015613</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MW69DX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015637</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O6YPAI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015662</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PW98B2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015580</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TEVN84</code></td><td>(not populated on an original Purchase request)</td><td>13</td><td>TC-015596, TC-015598, TC-015599, TC-015600, TC-015602, TC-015603, TC-015608, TC-015609, TC-015610, TC-015611, TC-015616, TC-015617, TC-015619</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UKCKZG</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-015561, TC-015563, TC-015564, TC-015565, TC-015567, TC-015568, TC-015573, TC-015574, TC-015575, TC-015576, TC-015577, TC-015578, TC-015579, TC-015585, TC-015587, TC-015588</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XHDFQX</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-015620, TC-015622, TC-015623, TC-015624, TC-015626, TC-015627, TC-015632, TC-015633, TC-015634, TC-015635, TC-015636, TC-015641, TC-015642, TC-015644</td></tr></tbody></table>

</details>

---

## Defect 5: Totals Request is sent without the merchant password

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 6 · `requires_review` 12<br>**Example:** **TC-015581**<br>**Test case IDs:** TC-015581, TC-015613, TC-015638, TC-015663, TC-015674..TC-015675, TC-015682..TC-015683, TC-015690..TC-015691, TC-015698..TC-015699<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-015581** (BR53_TS1_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015613 (BR53_TS2_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015638 (BR53_TS3_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015663 (BR53_TS4_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015674 (BR53_TS5_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015675 (BR53_TS5_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015682 (BR53_TS6_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015683 (BR53_TS6_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015690 (BR53_TS7_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015691 (BR53_TS7_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015698 (BR53_TS8_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015699 (BR53_TS8_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-015581** (BR53_TS1_TC15) · Positive · running_total<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015581.step1.purchase.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015581.step1.purchase.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "590887505214516363457898",
      "CardDiscretionaryBlockData": "564007235124243508564415668146170320298178025258127",
      "EncryptedPINBlockData": "BADC57A145FB487C71D665263D53E9016B34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155811",
      "ApprovalNumber": "8XEHVT",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T564082002A654763811686676911C692476",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0455273201",
      "CustomerLastName": "G69KFVMJ2CG3CBGWOHIYN4EX",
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

<br>**Step 2 - totals - Totals Request** ([TD-TC-015581.step2.totals.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015581.step2.totals.json>))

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
      "HardwareVersion": "X32ELQNO",
      "SoftwareVersion": "XZM71X1N",
      "FirmwareVersion": "19KE2GZB",
      "SequenceNumber": "155812",
      "CurrencyCode": "840",
      "GrandTotal": "00001500",
      "CardLabel": "CK  ",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00001500"
    }
  }
}
```

**What is wrong:** Step 2 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-015581.step2.totals.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015581.step2.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>12</td><td>TC-015581 (step 2), TC-015613 (step 2), TC-015638 (step 2), TC-015663 (step 2), TC-015674 (step 3), TC-015675 (step 2), TC-015682 (step 3), TC-015683 (step 2), TC-015690 (step 3), TC-015691 (step 2), TC-015698 (step 3), TC-015699 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-015587**<br>**Test case IDs:** TC-015587, TC-015619, TC-015644, TC-015669<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-015587** (BR53_TS1_TC17) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015619 (BR53_TS2_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015644 (BR53_TS3_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015669 (BR53_TS4_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-015587** (BR53_TS1_TC17) · Positive · response_check<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015587.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015587.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155871",
      "ApprovalNumber": "UKCKZG",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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
          "VariableInformation": "5475"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-015587.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015587.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-015587, TC-015619, TC-015644, TC-015669</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-015661**<br>**Test case IDs:** TC-015661<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-015661** (BR53_TS4_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-015661** (BR53_TS4_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015661.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015661.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "367681468439355489317020",
      "CardDiscretionaryBlockData": "659458874265908364712502463779936459066805363783604",
      "EncryptedPINBlockData": "92EE564D297B5B17BBF5F869E0D560AB3BC5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "156611",
      "ApprovalNumber": "4GEK89",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T791184733A298698089253473561C517963",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "2805585762",
      "CustomerLastName": "LPI902D1X0K0F0LXMFWV4JS9",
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
      "TokenPANSuffix": "7234",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-015661.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015661.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-015661</td></tr></tbody></table>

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

**32 test cases · 0 test data files** (32 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 32 · `needs_client_input` 12 · `requires_review` 32<br>**Example:** **TC-015670**<br>**Test case IDs:** TC-015588..TC-015595, TC-015670..TC-015675, TC-015678..TC-015683, TC-015686..TC-015691, TC-015694..TC-015699<br>

<details><summary>All 32 test cases (ID - name)</summary>

• TC-015588 (BR53_TS1_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015589 (BR53_TS1_TC19) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015590 (BR53_TS1_TC20) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-015591 (BR53_TS1_TC21) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-015592 (BR53_TS1_TC22) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-015593 (BR53_TS1_TC23) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-015594 (BR53_TS1_TC24) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-015595 (BR53_TS1_TC25) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-015670** (BR53_TS5_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-015671 (BR53_TS5_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015672 (BR53_TS5_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015673 (BR53_TS5_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015674 (BR53_TS5_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015675 (BR53_TS5_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015678 (BR53_TS6_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-015679 (BR53_TS6_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015680 (BR53_TS6_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015681 (BR53_TS6_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015682 (BR53_TS6_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015683 (BR53_TS6_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015686 (BR53_TS7_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-015687 (BR53_TS7_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015688 (BR53_TS7_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015689 (BR53_TS7_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015690 (BR53_TS7_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015691 (BR53_TS7_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015694 (BR53_TS8_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-015695 (BR53_TS8_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015696 (BR53_TS8_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015697 (BR53_TS8_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015698 (BR53_TS8_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015699 (BR53_TS8_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-015` · High

</td>
<td align="left" valign="top">

**Test cases for check processing (Purchase only) use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for check processing (Purchase only); the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Check test cases use Authorization Only, Mail/Phone, Merchandise Return, Reversal (outside ECA/TeleCheck), Account Verification, Balance Inquiry, Cancellation and Time-out Reversal; 10.8.2 (p.132) supports only Purchase.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.2 Supported Transaction Types: "The following transaction is supported for check processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "This data element must be present in all Void transaction requests." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=249>)

</td>
<td align="left" valign="top">

**Worked example - TC-015670** (BR53_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015670.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015670.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "125012395842756056003212",
      "CardDiscretionaryBlockData": "601561828993830698829256761794905738203931479365894",
      "EncryptedPINBlockData": "0EEF9526CCC8BE40C66C9F964A6B0861F177",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "156701",
      "ApprovalNumber": "FHUEV3",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T027874737A055887166090795493C326266",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "5752580361",
      "CustomerLastName": "D4VNJYIHL5F62O0RWM0FK7Y0",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for check processing (Purchase only) ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/paypoint_check/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.132](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=132>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 32 occurrences of D-PRG-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>24</td><td>TC-015670, TC-015671, TC-015672, TC-015673, TC-015674, TC-015675, TC-015678, TC-015679, TC-015680, TC-015681, TC-015682, TC-015683, TC-015686, TC-015687, TC-015688, TC-015689, TC-015690, TC-015691, TC-015694, TC-015695, TC-015696, TC-015697, TC-015698, TC-015699</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015588</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>7</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015590</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>8</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015591</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015595</td></tr><tr><td>6</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015589</td></tr><tr><td>7</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015594</td></tr><tr><td>8</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015593</td></tr><tr><td>9</td><td><code>/tx_legs/0/code</code></td><td><code>Z</code></td><td>a transaction type supported for check processing (Purchase only)</td><td>1</td><td>TC-015592</td></tr></tbody></table>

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

**102 test cases · 126 test data files** (89 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 102 · `needs_client_input` 68 · `requires_review` 101<br>**Example:** **TC-015561**<br>**Test case IDs:** TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015590, TC-015594..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669..TC-015676, TC-015678..TC-015703<br>

<details><summary>All 102 test cases (ID - name)</summary>

• **TC-015561** (BR53_TS1_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015563 (BR53_TS1_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015564 (BR53_TS1_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015565 (BR53_TS1_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015567 (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015568 (BR53_TS1_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015573 (BR53_TS1_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015574 (BR53_TS1_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015575 (BR53_TS1_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015576 (BR53_TS1_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015577 (BR53_TS1_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved<br>• TC-015578 (BR53_TS1_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015579 (BR53_TS1_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015580 (BR53_TS1_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015581 (BR53_TS1_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015585 (BR53_TS1_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015587 (BR53_TS1_TC17) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015588 (BR53_TS1_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015589 (BR53_TS1_TC19) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015590 (BR53_TS1_TC20) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-015594 (BR53_TS1_TC24) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-015595 (BR53_TS1_TC25) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015596 (BR53_TS2_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015598 (BR53_TS2_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015599 (BR53_TS2_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015600 (BR53_TS2_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015602 (BR53_TS2_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015603 (BR53_TS2_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015608 (BR53_TS2_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015609 (BR53_TS2_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015610 (BR53_TS2_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015611 (BR53_TS2_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015612 (BR53_TS2_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015613 (BR53_TS2_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015616 (BR53_TS2_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015617 (BR53_TS2_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015619 (BR53_TS2_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015620 (BR53_TS3_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015622 (BR53_TS3_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015623 (BR53_TS3_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015624 (BR53_TS3_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015626 (BR53_TS3_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015627 (BR53_TS3_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015632 (BR53_TS3_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015633 (BR53_TS3_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015634 (BR53_TS3_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015635 (BR53_TS3_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015636 (BR53_TS3_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015637 (BR53_TS3_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015638 (BR53_TS3_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015641 (BR53_TS3_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015642 (BR53_TS3_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015644 (BR53_TS3_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015645 (BR53_TS4_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015647 (BR53_TS4_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015648 (BR53_TS4_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015649 (BR53_TS4_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015651 (BR53_TS4_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015652 (BR53_TS4_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015657 (BR53_TS4_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015658 (BR53_TS4_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015659 (BR53_TS4_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015660 (BR53_TS4_TC10) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm)<br>• TC-015661 (BR53_TS4_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015662 (BR53_TS4_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015663 (BR53_TS4_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015666 (BR53_TS4_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015667 (BR53_TS4_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015669 (BR53_TS4_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015670 (BR53_TS5_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-015671 (BR53_TS5_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015672 (BR53_TS5_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015673 (BR53_TS5_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015674 (BR53_TS5_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015675 (BR53_TS5_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015676 (BR53_TS5_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015678 (BR53_TS6_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-015679 (BR53_TS6_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015680 (BR53_TS6_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015681 (BR53_TS6_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015682 (BR53_TS6_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015683 (BR53_TS6_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015684 (BR53_TS6_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015685 (BR53_TS6_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015686 (BR53_TS7_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-015687 (BR53_TS7_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015688 (BR53_TS7_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015689 (BR53_TS7_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015690 (BR53_TS7_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015691 (BR53_TS7_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015692 (BR53_TS7_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015693 (BR53_TS7_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015694 (BR53_TS8_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-015695 (BR53_TS8_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015696 (BR53_TS8_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015697 (BR53_TS8_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015698 (BR53_TS8_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015699 (BR53_TS8_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015700 (BR53_TS8_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015701 (BR53_TS8_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015702 (BR53_TS7_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-015703 (BR53_TS43_TC1) - BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-009` · Medium

</td>
<td align="left" valign="top">

**Alternate MICR Indicator Y is sent only when the MICR data is in the alternate RAW TOAD format; TAC-format MICR data leaves it empty.**<br><br>**Why this is a defect:** 2026-5 defines the TAC format (T...A...C...) and states that Y indicates that the Alternate MICR format is being sent.<br><br>**Effect:** The host parses TAC data as RAW TOAD, so the routing, account and check numbers are read incorrectly.<br><br>**Fix:** Leave Alternate MICR Indicator empty for TAC-format MICR data, or send RAW TOAD MICR data with Y.<br><br>**Review:** ❌ confirmed - Alternate MICR Indicator Y (alternate RAW TOAD format, p.243 and p.245) is sent with TAC-format MICR data (T...A...C..., p.242).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.242 (12-25)**, 12.9 Check Data Segment: "Full MICR Line – TAC Format -  Example T999999999A999999999999999999C999999" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=242>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.243 (12-26)**, 12.9 Check Data Segment: "Merchants who want support for the RAW MICR format should send Alternate MICR Indicator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=243>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.245 (12-28)**, 12.9 Check Data Segment: "Value ‘Y’ - Indicates that the Alternate MICR format is being sent from the terminal." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=245>)

</td>
<td align="left" valign="top">

**Worked example - TC-015561** (BR53_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155611",
      "ApprovalNumber": "UKCKZG",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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

**What is wrong:** Step 1 **Check Data Segment → AlternateMICRIND**<br>• **Actual** = `Y` ❌<br>• **Expected** = (empty) for TAC-format MICR data - Y only with RAW TOAD MICR data ✅<br>• **Note**: MICR Data T611509309A971771454766653298C433842 is in TAC format (T...A...C...)<br><br>**Check by hand:** [TD-TC-015561.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015561.json>) → `/Financial Transaction Request/Check Data Segment/AlternateMICRIND` → [PDF p.242](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=242>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 126 occurrences of D-FLD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Check Data Segment/AlternateMICRIND</code></td><td><code>Y</code></td><td>(empty) for TAC-format MICR data - Y only with RAW TOAD MICR data</td><td>126</td><td>TC-015561, TC-015563, TC-015564, TC-015565, TC-015567, TC-015568, TC-015573, TC-015574, TC-015575, TC-015576, TC-015577, TC-015578, TC-015579, TC-015580, TC-015580 (step 2), TC-015581, TC-015585, TC-015587, TC-015588, TC-015589, TC-015590, TC-015594, TC-015595, TC-015596, TC-015598, TC-015599, TC-015600, TC-015602, TC-015603, TC-015608, TC-015609, TC-015610, TC-015611, TC-015612, TC-015612 (step 2), TC-015613, TC-015616, TC-015617, TC-015619, TC-015620, TC-015622, TC-015623, TC-015624, TC-015626, TC-015627, TC-015632, TC-015633, TC-015634, TC-015635, TC-015636, TC-015637, TC-015637 (step 2), TC-015638, TC-015641, TC-015642, TC-015644, TC-015645, TC-015647, TC-015648, TC-015649, TC-015651, TC-015652, TC-015657, TC-015658, TC-015659, TC-015660, TC-015661, TC-015662, TC-015662 (step 2), TC-015663, TC-015666, TC-015667, TC-015669, TC-015670, TC-015671, TC-015671 (step 2), TC-015672, TC-015672 (step 2), TC-015673, TC-015673 (step 2), TC-015674, TC-015674 (step 2), TC-015675, TC-015676, TC-015676 (step 2), TC-015678, TC-015679, TC-015679 (step 2), TC-015680, TC-015680 (step 2), TC-015681, TC-015681 (step 2), TC-015682, TC-015682 (step 2), TC-015683, TC-015684, TC-015684 (step 2), TC-015685, TC-015686, TC-015687, TC-015687 (step 2), TC-015688, TC-015688 (step 2), TC-015689, TC-015689 (step 2), TC-015690, TC-015690 (step 2), TC-015691, TC-015692, TC-015692 (step 2), TC-015693, TC-015694, TC-015695, TC-015695 (step 2), TC-015696, TC-015696 (step 2), TC-015697, TC-015697 (step 2), TC-015698, TC-015698 (step 2), TC-015699, TC-015700, TC-015700 (step 2), TC-015701, TC-015702, TC-015703</td></tr></tbody></table>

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

**38 test cases · 38 test data files** (31 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 38 · `needs_client_input` 19 · `requires_review` 38<br>**Example:** **TC-015670**<br>**Test case IDs:** TC-015588..TC-015591, TC-015593..TC-015595, TC-015670..TC-015676, TC-015678..TC-015701<br>

<details><summary>All 38 test cases (ID - name)</summary>

• TC-015588 (BR53_TS1_TC18) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015589 (BR53_TS1_TC19) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015590 (BR53_TS1_TC20) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-015591 (BR53_TS1_TC21) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-015593 (BR53_TS1_TC23) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-015594 (BR53_TS1_TC24) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-015595 (BR53_TS1_TC25) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-015670** (BR53_TS5_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-015671 (BR53_TS5_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015672 (BR53_TS5_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015673 (BR53_TS5_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015674 (BR53_TS5_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015675 (BR53_TS5_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015676 (BR53_TS5_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015678 (BR53_TS6_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-015679 (BR53_TS6_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015680 (BR53_TS6_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015681 (BR53_TS6_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015682 (BR53_TS6_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015683 (BR53_TS6_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015684 (BR53_TS6_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015685 (BR53_TS6_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015686 (BR53_TS7_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-015687 (BR53_TS7_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015688 (BR53_TS7_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015689 (BR53_TS7_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015690 (BR53_TS7_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015691 (BR53_TS7_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015692 (BR53_TS7_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015693 (BR53_TS7_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015694 (BR53_TS8_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-015695 (BR53_TS8_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015696 (BR53_TS8_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015697 (BR53_TS8_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015698 (BR53_TS8_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015699 (BR53_TS8_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015700 (BR53_TS8_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015701 (BR53_TS8_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-015670** (BR53_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015670.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015670.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "125012395842756056003212",
      "CardDiscretionaryBlockData": "601561828993830698829256761794905738203931479365894",
      "EncryptedPINBlockData": "0EEF9526CCC8BE40C66C9F964A6B0861F177",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "156701",
      "ApprovalNumber": "FHUEV3",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T027874737A055887166090795493C326266",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "5752580361",
      "CustomerLastName": "D4VNJYIHL5F62O0RWM0FK7Y0",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-015670.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015670.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 38 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>38</td><td>TC-015588, TC-015589, TC-015590, TC-015591, TC-015593, TC-015594, TC-015595, TC-015670, TC-015671, TC-015672, TC-015673, TC-015674, TC-015675, TC-015676, TC-015678, TC-015679, TC-015680, TC-015681, TC-015682, TC-015683, TC-015684, TC-015685, TC-015686, TC-015687, TC-015688, TC-015689, TC-015690, TC-015691, TC-015692, TC-015693, TC-015694, TC-015695, TC-015696, TC-015697, TC-015698, TC-015699, TC-015700, TC-015701</td></tr></tbody></table>

</details>

---

## Defect 11: Manually keyed check is sent without its Check Number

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

**25 test cases · 31 test data files** (20 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 25 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-015620**<br>**Test case IDs:** TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015634, TC-015636..TC-015638, TC-015641..TC-015642, TC-015644, TC-015686..TC-015693, TC-015702..TC-015703<br>

<details><summary>All 25 test cases (ID - name)</summary>

• **TC-015620** (BR53_TS3_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015622 (BR53_TS3_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015623 (BR53_TS3_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015624 (BR53_TS3_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015626 (BR53_TS3_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015627 (BR53_TS3_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015632 (BR53_TS3_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015633 (BR53_TS3_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015634 (BR53_TS3_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015636 (BR53_TS3_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015637 (BR53_TS3_TC12) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015638 (BR53_TS3_TC13) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015641 (BR53_TS3_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015642 (BR53_TS3_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015644 (BR53_TS3_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015686 (BR53_TS7_TC2) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-015687 (BR53_TS7_TC3) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015688 (BR53_TS7_TC4) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015689 (BR53_TS7_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015690 (BR53_TS7_TC6) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015691 (BR53_TS7_TC7) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015692 (BR53_TS7_TC8) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015693 (BR53_TS7_TC9) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-015702 (BR53_TS7_TC1) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm)<br>• TC-015703 (BR53_TS43_TC1) - BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-010` · Medium

</td>
<td align="left" valign="top">

**When check data is keyed (PAN Entry Mode 01), Field 8 Check Number is required.**<br><br>**Why this is a defect:** 2026-5 marks Check Number as required for manually keyed check data.<br><br>**Effect:** The check cannot be identified by the check service, so the keyed check test does not exercise a valid request.<br><br>**Fix:** Send the check number (up to 8 characters) on manually keyed check requests.<br><br>**Review:** ❌ confirmed - Manually keyed checks (PAN Entry Mode 01) are sent without Check Number, which p.244 requires for manually keyed check data.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.244 (12-27)**, 12.9 Check Data Segment: "Identifies the check number.  Required for manually keyed check data." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=244>)

</td>
<td align="left" valign="top">

**Worked example - TC-015620** (BR53_TS3_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015620.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015620.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "118",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "045"
      },
      "AccountNumber": "789802020637802731018448",
      "CardDiscretionaryBlockData": "0227",
      "EncryptedPINBlockData": "0FCEFC3610FDDFAC0C1C5CC709D68347B4DD",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "156201",
      "ApprovalNumber": "XHDFQX",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T063772534A119392355109122354C546629",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the check number (up to 8 characters; required for manually keyed check data)  [D-PRS-010]
      "CustomerPhoneNumber": "5565151061",
      "CustomerLastName": "YARTRG415KMDJRZOOLV35BTH",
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

**What is wrong:** Step 1 **Check Data Segment → CheckNumber**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the check number (up to 8 characters; required for manually keyed check data) ✅<br>• **Note**: POS Entry Mode 011 (manual/keyed)<br><br>**Check by hand:** [TD-TC-015620.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015620.json>) → `/Financial Transaction Request/Check Data Segment/CheckNumber` → [PDF p.244](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=244>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 31 occurrences of D-PRS-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Check Data Segment/CheckNumber</code></td><td><code>(empty)</code></td><td>the check number (up to 8 characters; required for manually keyed check data)</td><td>31</td><td>TC-015620, TC-015622, TC-015623, TC-015624, TC-015626, TC-015627, TC-015632, TC-015633, TC-015634, TC-015636, TC-015637, TC-015637 (step 2), TC-015638, TC-015641, TC-015642, TC-015644, TC-015686, TC-015687, TC-015687 (step 2), TC-015688, TC-015688 (step 2), TC-015689, TC-015689 (step 2), TC-015690, TC-015690 (step 2), TC-015691, TC-015692, TC-015692 (step 2), TC-015693, TC-015702, TC-015703</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-015567**<br>**Test case IDs:** TC-015567, TC-015602, TC-015626, TC-015651<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-015567** (BR53_TS1_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015602 (BR53_TS2_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015626 (BR53_TS3_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015651 (BR53_TS4_TC5) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-015567** (BR53_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015567.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015567.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155671",
      "ApprovalNumber": "UKCKZG",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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
          "VariableInformation": "68322017"  // ❌ ACTUAL "68322017" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `68322017` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '68322017' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-015567.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015567.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>48734858</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015651</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>50618940</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015626</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>68322017</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015567</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>69949503</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015602</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-015585**<br>**Test case IDs:** TC-015585, TC-015617, TC-015642, TC-015667<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-015585** (BR53_TS1_TC16) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015617 (BR53_TS2_TC14) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015642 (BR53_TS3_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015667 (BR53_TS4_TC15) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-015585** (BR53_TS1_TC16) · Positive · response_check<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015585.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015585.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "851608325831525139442436",
      "CardDiscretionaryBlockData": "846555507991336152282399732771332571316577854457363",
      "EncryptedPINBlockData": "EE9FAE05EEDB366DA1F9380144BA8DAE493C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "155851",
      "ApprovalNumber": "UKCKZG",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T611509309A971771454766653298C433842",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "8336065570",
      "CustomerLastName": "S2I4X3Z010CV00EWY2K1OKS3",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-015585.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015585.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-015585, TC-015617, TC-015642, TC-015667</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-015661**<br>**Test case IDs:** TC-015661<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-015661** (BR53_TS4_TC11) - BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-015661** (BR53_TS4_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015661.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015661.json>))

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
        "CardType": "045"
      },
      "AccountNumber": "367681468439355489317020",
      "CardDiscretionaryBlockData": "659458874265908364712502463779936459066805363783604",
      "EncryptedPINBlockData": "92EE564D297B5B17BBF5F869E0D560AB3BC5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "156611",
      "ApprovalNumber": "4GEK89",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T791184733A298698089253473561C517963",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "2805585762",
      "CustomerLastName": "LPI902D1X0K0F0LXMFWV4JS9",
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
      "TokenPANSuffix": "7234",  // ❌ ACTUAL "7234" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `7234` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-015661.json](<../../../Full-run-11_Dec/paypoint_check/test_data/TD-TC-015661.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>7234</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-015661</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 7 candidate(s) not reported: intended violation of a negative test class<br>• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011649Z` · 2026-12-13 01:16 UTC
