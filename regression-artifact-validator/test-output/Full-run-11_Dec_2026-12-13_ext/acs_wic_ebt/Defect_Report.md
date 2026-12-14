# Full-run-11_Dec - acs_wic_ebt (BR87 BUYPASS ATL105 ACS WIC EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/acs_wic_ebt](<../../../Full-run-11_Dec/acs_wic_ebt>) - BR `acs_wic_ebt` (BR87 BUYPASS ATL105 ACS WIC EBT, build `full-atl105-6d05e5b40d`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

183 TCs (162 positive / 21 negative; 104 multi-step) · 331 test data files · 112 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `blocked_verification` 183; **status_reasons:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183 (of 183 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 183 of these test cases (status_reasons: `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183).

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

Rules on 100%: 331/331 test data files and 183/183 test cases evaluated by 142 rules; AI review: 31/31 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**12 defects** (10 test data · 2 test design · 0 BR / scenario) in 183 test cases and 331 test data files; High 7 · Medium 4 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>183</td><td>295</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>92</td><td>148</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>96</td><td>100</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>36</td><td>36</td></tr>
<tr><td>5</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-PRG-009</code> Transaction type not supported for EBT processing</td><td>Test design defect</td><td>High</td><td>47</td><td>0</td></tr>
<tr><td>8</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>183</td><td>283</td></tr>
<tr><td>9</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>100</td><td>128</td></tr>
<tr><td>10</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>12</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>8</td><td>0</td></tr>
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

**183 test cases · 295 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183<br>**Example:** **TC-023200**<br>**Test case IDs:** TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265..TC-023266, TC-023268..TC-023270, TC-023272..TC-023273, TC-023277..TC-023291, TC-023293..TC-023294, TC-023296..TC-023297, TC-023299..TC-023301, TC-023303..TC-023304, TC-023308..TC-023321, TC-023323..TC-023324, TC-023326..TC-023339, TC-023341..TC-023386, TC-023388..TC-023404, TC-023406..TC-023414<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-023200** (BR87_TS1_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023202 (BR87_TS1_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023203 (BR87_TS1_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023204 (BR87_TS1_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023206 (BR87_TS1_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023207 (BR87_TS1_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023211 (BR87_TS1_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023212 (BR87_TS1_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023213 (BR87_TS1_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023214 (BR87_TS1_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023215 (BR87_TS1_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023216 (BR87_TS1_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-023217 (BR87_TS1_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023218 (BR87_TS1_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023219 (BR87_TS1_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023220 (BR87_TS1_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023221 (BR87_TS1_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023222 (BR87_TS1_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023223 (BR87_TS1_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023224 (BR87_TS1_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023225 (BR87_TS1_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023226 (BR87_TS1_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023227 (BR87_TS1_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023230 (BR87_TS1_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023232 (BR87_TS1_TC25) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023233 (BR87_TS1_TC26) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023234 (BR87_TS1_TC27) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023235 (BR87_TS1_TC28) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023236 (BR87_TS2_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023238 (BR87_TS2_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023239 (BR87_TS2_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023240 (BR87_TS2_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023242 (BR87_TS2_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023243 (BR87_TS2_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023247 (BR87_TS2_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023248 (BR87_TS2_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023249 (BR87_TS2_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023250 (BR87_TS2_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023251 (BR87_TS2_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023252 (BR87_TS2_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023253 (BR87_TS2_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023254 (BR87_TS2_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023255 (BR87_TS2_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023256 (BR87_TS2_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023257 (BR87_TS2_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023258 (BR87_TS2_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023259 (BR87_TS2_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023260 (BR87_TS2_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023262 (BR87_TS2_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023263 (BR87_TS2_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023265 (BR87_TS2_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023266 (BR87_TS3_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023268 (BR87_TS3_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023269 (BR87_TS3_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023270 (BR87_TS3_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023272 (BR87_TS3_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023273 (BR87_TS3_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023277 (BR87_TS3_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023278 (BR87_TS3_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023279 (BR87_TS3_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023280 (BR87_TS3_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-023281 (BR87_TS3_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023282 (BR87_TS3_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023283 (BR87_TS3_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023284 (BR87_TS3_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023285 (BR87_TS3_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023286 (BR87_TS3_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023287 (BR87_TS3_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023288 (BR87_TS3_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023289 (BR87_TS3_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023290 (BR87_TS3_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023291 (BR87_TS3_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023293 (BR87_TS3_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023294 (BR87_TS3_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023296 (BR87_TS3_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023297 (BR87_TS4_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023299 (BR87_TS4_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023300 (BR87_TS4_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023301 (BR87_TS4_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023303 (BR87_TS4_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023304 (BR87_TS4_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023308 (BR87_TS4_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023309 (BR87_TS4_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023310 (BR87_TS4_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023311 (BR87_TS4_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023312 (BR87_TS4_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023313 (BR87_TS4_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023314 (BR87_TS4_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023315 (BR87_TS4_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023316 (BR87_TS4_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023317 (BR87_TS4_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023318 (BR87_TS4_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023319 (BR87_TS4_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023320 (BR87_TS4_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023321 (BR87_TS4_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023323 (BR87_TS4_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023324 (BR87_TS4_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023326 (BR87_TS4_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023327 (BR87_TS5_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-023328 (BR87_TS5_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-023329 (BR87_TS5_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-023330 (BR87_TS5_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-023331 (BR87_TS5_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023332 (BR87_TS5_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023333 (BR87_TS5_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-023334 (BR87_TS5_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-023335 (BR87_TS5_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-023336 (BR87_TS5_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023337 (BR87_TS5_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023338 (BR87_TS5_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023339 (BR87_TS5_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-023341 (BR87_TS6_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-023342 (BR87_TS6_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023343 (BR87_TS6_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023344 (BR87_TS6_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023345 (BR87_TS6_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023346 (BR87_TS6_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023347 (BR87_TS6_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023348 (BR87_TS6_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023349 (BR87_TS6_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023350 (BR87_TS6_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023351 (BR87_TS6_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023352 (BR87_TS6_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023353 (BR87_TS6_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023354 (BR87_TS6_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023355 (BR87_TS7_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-023356 (BR87_TS7_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023357 (BR87_TS7_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023358 (BR87_TS7_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023359 (BR87_TS7_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023360 (BR87_TS7_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023361 (BR87_TS7_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023362 (BR87_TS7_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023363 (BR87_TS7_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023364 (BR87_TS7_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023365 (BR87_TS7_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023366 (BR87_TS7_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023367 (BR87_TS7_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023368 (BR87_TS7_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023369 (BR87_TS8_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-023370 (BR87_TS8_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023371 (BR87_TS8_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023372 (BR87_TS8_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023373 (BR87_TS8_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023374 (BR87_TS8_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023375 (BR87_TS8_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023376 (BR87_TS8_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023377 (BR87_TS8_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023378 (BR87_TS8_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023379 (BR87_TS8_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023380 (BR87_TS8_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023381 (BR87_TS8_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023382 (BR87_TS8_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023383 (BR87_TS9_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-023384 (BR87_TS9_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023385 (BR87_TS9_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023386 (BR87_TS9_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023388 (BR87_TS10_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023389 (BR87_TS10_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023390 (BR87_TS10_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023391 (BR87_TS10_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023392 (BR87_TS10_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023393 (BR87_TS11_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023394 (BR87_TS11_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023395 (BR87_TS11_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023396 (BR87_TS11_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023397 (BR87_TS11_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023398 (BR87_TS12_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023399 (BR87_TS12_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023400 (BR87_TS12_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023401 (BR87_TS12_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023402 (BR87_TS12_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023403 (BR87_TS13_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-023404 (BR87_TS13_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023406 (BR87_TS14_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-023407 (BR87_TS14_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023408 (BR87_TS14_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023409 (BR87_TS15_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-023410 (BR87_TS15_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023411 (BR87_TS15_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023412 (BR87_TS16_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-023413 (BR87_TS16_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023414 (BR87_TS16_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-023200** (BR87_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",  // ❌ ACTUAL "165" → ✅ EXPECTED: 183  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "245276405532428267240229",
      "CardDiscretionaryBlockData": "839022746263155951361052914161300384587693733063213",
      "EncryptedPINBlockData": "6D6B65A6CE25B5AE090A6C6EC0C2F7BD4659",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232001",
      "ApprovalNumber": "GZCW4J",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2869186354",
      "JobNumber": "7649174916",
      "DriverIdentificationNumber": "4400130913",
      "FleetEmployeeNumber": "6965194283",
      "License": "5754979245",
      "JobID": "811783535166",
      "Department": "107656852161",
      "CustomerData": "329102626318",
      "UserID": "906999186917",
      "VehicleID": "77794918",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 295 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-023285 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>3</td><td>TC-023409, TC-023410, TC-023411</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-023283 (step 2), TC-023284 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>68</td><td>TC-023266, TC-023268, TC-023269, TC-023270, TC-023272, TC-023273, TC-023277, TC-023278, TC-023279, TC-023280, TC-023281, TC-023281 (step 2), TC-023282, TC-023282 (step 2), TC-023283, TC-023284, TC-023285, TC-023286, TC-023286 (step 2), TC-023286 (step 3), TC-023287, TC-023287 (step 2), TC-023288, TC-023288 (step 2), TC-023288 (step 3), TC-023288 (step 4), TC-023289, TC-023289 (step 2), TC-023290, TC-023290 (step 2), TC-023291, TC-023293, TC-023294, TC-023296, TC-023355, TC-023356, TC-023357, TC-023357 (step 2), TC-023358, TC-023358 (step 2), TC-023359, TC-023359 (step 2), TC-023359 (step 3), TC-023360, TC-023360 (step 2), TC-023360 (step 3), TC-023361, TC-023361 (step 2), TC-023362, TC-023362 (step 2), TC-023363, TC-023363 (step 2), TC-023363 (step 3), TC-023364, TC-023364 (step 2), TC-023365, TC-023365 (step 2), TC-023366, TC-023367, TC-023367 (step 2), TC-023368, TC-023393, TC-023394, TC-023394 (step 2), TC-023395, TC-023395 (step 2), TC-023396, TC-023397</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-023221 (step 2), TC-023254 (step 2), TC-023315 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>8</td><td>TC-023403, TC-023404, TC-023406, TC-023407, TC-023408, TC-023412, TC-023413, TC-023414</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-023219 (step 2), TC-023220 (step 2), TC-023252 (step 2), TC-023253 (step 2), TC-023313 (step 2), TC-023314 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>204</td><td>TC-023200, TC-023202, TC-023203, TC-023204, TC-023206, TC-023207, TC-023211, TC-023212, TC-023213, TC-023214, TC-023215, TC-023216, TC-023217, TC-023217 (step 2), TC-023218, TC-023218 (step 2), TC-023219, TC-023220, TC-023221, TC-023222, TC-023222 (step 2), TC-023222 (step 3), TC-023223, TC-023223 (step 2), TC-023224, TC-023224 (step 2), TC-023224 (step 3), TC-023224 (step 4), TC-023225, TC-023225 (step 2), TC-023226, TC-023226 (step 2), TC-023227, TC-023230, TC-023232, TC-023233, TC-023234, TC-023235, TC-023236, TC-023238, TC-023239, TC-023240, TC-023242, TC-023243, TC-023247, TC-023248, TC-023249, TC-023250, TC-023250 (step 2), TC-023251, TC-023251 (step 2), TC-023252, TC-023253, TC-023254, TC-023255, TC-023255 (step 2), TC-023255 (step 3), TC-023256, TC-023256 (step 2), TC-023257, TC-023257 (step 2), TC-023257 (step 3), TC-023257 (step 4), TC-023258, TC-023258 (step 2), TC-023259, TC-023259 (step 2), TC-023260, TC-023262, TC-023263, TC-023265, TC-023297, TC-023299, TC-023300, TC-023301, TC-023303, TC-023304, TC-023308, TC-023309, TC-023310, TC-023311, TC-023311 (step 2), TC-023312, TC-023312 (step 2), TC-023313, TC-023314, TC-023315, TC-023316, TC-023316 (step 2), TC-023316 (step 3), TC-023317, TC-023317 (step 2), TC-023318, TC-023318 (step 2), TC-023318 (step 3), TC-023318 (step 4), TC-023319, TC-023319 (step 2), TC-023320, TC-023320 (step 2), TC-023321, TC-023323, TC-023324, TC-023326, TC-023327, TC-023328, TC-023329, TC-023329 (step 2), TC-023330, TC-023330 (step 2), TC-023331, TC-023331 (step 2), TC-023331 (step 3), TC-023332, TC-023332 (step 2), TC-023332 (step 3), TC-023333, TC-023333 (step 2), TC-023334, TC-023334 (step 2), TC-023335, TC-023335 (step 2), TC-023335 (step 3), TC-023336, TC-023336 (step 2), TC-023337, TC-023337 (step 2), TC-023338, TC-023339, TC-023339 (step 2), TC-023341, TC-023342, TC-023343, TC-023343 (step 2), TC-023344, TC-023344 (step 2), TC-023345, TC-023345 (step 2), TC-023345 (step 3), TC-023346, TC-023346 (step 2), TC-023346 (step 3), TC-023347, TC-023347 (step 2), TC-023348, TC-023348 (step 2), TC-023349, TC-023349 (step 2), TC-023349 (step 3), TC-023350, TC-023350 (step 2), TC-023351, TC-023351 (step 2), TC-023352, TC-023353, TC-023353 (step 2), TC-023354, TC-023369, TC-023370, TC-023371, TC-023371 (step 2), TC-023372, TC-023372 (step 2), TC-023373, TC-023373 (step 2), TC-023373 (step 3), TC-023374, TC-023374 (step 2), TC-023374 (step 3), TC-023375, TC-023375 (step 2), TC-023376, TC-023376 (step 2), TC-023377, TC-023377 (step 2), TC-023377 (step 3), TC-023378, TC-023378 (step 2), TC-023379, TC-023379 (step 2), TC-023380, TC-023381, TC-023381 (step 2), TC-023382, TC-023383, TC-023384, TC-023384 (step 2), TC-023385, TC-023385 (step 2), TC-023386, TC-023388, TC-023389, TC-023389 (step 2), TC-023390, TC-023390 (step 2), TC-023391, TC-023392, TC-023398, TC-023399, TC-023399 (step 2), TC-023400, TC-023400 (step 2), TC-023401, TC-023402</td></tr></tbody></table>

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

**92 test cases · 148 test data files** (83 positive / 9 negative)<br>**DEV status of these test cases:** `pending_sme` 92 · `needs_client_input` 92 · `requires_review` 92 · `blocked_verification` 92<br>**Example:** **TC-023200**<br>**Test case IDs:** TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265, TC-023327..TC-023339, TC-023341..TC-023354, TC-023383..TC-023386, TC-023388..TC-023392, TC-023403..TC-023404, TC-023406..TC-023408<br>

<details><summary>All 92 test cases (ID - name)</summary>

• **TC-023200** (BR87_TS1_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023202 (BR87_TS1_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023203 (BR87_TS1_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023204 (BR87_TS1_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023206 (BR87_TS1_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023207 (BR87_TS1_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023211 (BR87_TS1_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023212 (BR87_TS1_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023213 (BR87_TS1_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023214 (BR87_TS1_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023215 (BR87_TS1_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023216 (BR87_TS1_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-023217 (BR87_TS1_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023218 (BR87_TS1_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023219 (BR87_TS1_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023220 (BR87_TS1_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023221 (BR87_TS1_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023222 (BR87_TS1_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023223 (BR87_TS1_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023224 (BR87_TS1_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023225 (BR87_TS1_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023226 (BR87_TS1_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023227 (BR87_TS1_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023230 (BR87_TS1_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023232 (BR87_TS1_TC25) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023233 (BR87_TS1_TC26) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023234 (BR87_TS1_TC27) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023235 (BR87_TS1_TC28) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023236 (BR87_TS2_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023238 (BR87_TS2_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023239 (BR87_TS2_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023240 (BR87_TS2_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023242 (BR87_TS2_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023243 (BR87_TS2_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023247 (BR87_TS2_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023248 (BR87_TS2_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023249 (BR87_TS2_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023250 (BR87_TS2_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023251 (BR87_TS2_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023252 (BR87_TS2_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023253 (BR87_TS2_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023254 (BR87_TS2_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023255 (BR87_TS2_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023256 (BR87_TS2_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023257 (BR87_TS2_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023258 (BR87_TS2_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023259 (BR87_TS2_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023260 (BR87_TS2_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023262 (BR87_TS2_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023263 (BR87_TS2_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023265 (BR87_TS2_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023327 (BR87_TS5_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-023328 (BR87_TS5_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-023329 (BR87_TS5_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-023330 (BR87_TS5_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-023331 (BR87_TS5_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023332 (BR87_TS5_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023333 (BR87_TS5_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-023334 (BR87_TS5_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-023335 (BR87_TS5_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-023336 (BR87_TS5_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023337 (BR87_TS5_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023338 (BR87_TS5_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023339 (BR87_TS5_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-023341 (BR87_TS6_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-023342 (BR87_TS6_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023343 (BR87_TS6_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023344 (BR87_TS6_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023345 (BR87_TS6_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023346 (BR87_TS6_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023347 (BR87_TS6_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023348 (BR87_TS6_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023349 (BR87_TS6_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023350 (BR87_TS6_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023351 (BR87_TS6_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023352 (BR87_TS6_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023353 (BR87_TS6_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023354 (BR87_TS6_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023383 (BR87_TS9_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-023384 (BR87_TS9_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023385 (BR87_TS9_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023386 (BR87_TS9_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023388 (BR87_TS10_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023389 (BR87_TS10_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023390 (BR87_TS10_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023391 (BR87_TS10_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023392 (BR87_TS10_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023403 (BR87_TS13_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-023404 (BR87_TS13_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023406 (BR87_TS14_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-023407 (BR87_TS14_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023408 (BR87_TS14_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-023200** (BR87_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "245276405532428267240229",
      "CardDiscretionaryBlockData": "839022746263155951361052914161300384587693733063213",  // ❌ ACTUAL "839022746263155951361052914161300384587693733063213" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "6D6B65A6CE25B5AE090A6C6EC0C2F7BD4659",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232001",
      "ApprovalNumber": "GZCW4J",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2869186354",
      "JobNumber": "7649174916",
      "DriverIdentificationNumber": "4400130913",
      "FleetEmployeeNumber": "6965194283",
      "License": "5754979245",
      "JobID": "811783535166",
      "Department": "107656852161",
      "CustomerData": "329102626318",
      "UserID": "906999186917",
      "VehicleID": "77794918",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `839022746263155951361052914161300384587693733063213` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 148 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>000806406732926600560402199602380972581511093144596</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023351, TC-023351 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>001421397326505025232923237586894844612408208351521</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023219, TC-023219 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>016394390059894492317069278430708408367641191151951</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023218, TC-023218 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>018808225543094204665939381038586544335640489636768</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023403</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>023620177872416160100464129393977111123947109904429</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023256, TC-023256 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>024541307747161018922924990250732069504707090117430</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023335, TC-023335 (step 2), TC-023335 (step 3)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>045163752809461608419004238535827351212106688346035</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023254</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>054841413847206961803505948317360235450801989419297</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023384, TC-023384 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>079504073981406066569765880728165416802181130875785</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023222, TC-023222 (step 2), TC-023222 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>099356571301674250988348080362273051775065287210320</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023226, TC-023226 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>149712003131763827905563673197087978242377057115262</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023233</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>187973189350166417927507386019349843539476657708802</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023253, TC-023253 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>188403301329433333989387742188034708311020812972612</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023331, TC-023331 (step 2), TC-023331 (step 3)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>231626785424124894235215538779181185332948340293705</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023223, TC-023223 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>242211976839357687343746809711388858294631752217744</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023336, TC-023336 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>272019864699039647308652242624984444168230211317589</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023341, TC-023342, TC-023354</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>273182266788557829749290998594006643836290302245217</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023345, TC-023345 (step 2), TC-023345 (step 3)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>280869018923922061846446559945353482456901718712480</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023329, TC-023329 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>294113400102670940296947196478589977851116581531090</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023344, TC-023344 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>350413982955779455312815165762347342428303796455391</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023220, TC-023220 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>356780637181183385877228555992706283489937829311098</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023339, TC-023339 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>369409059996353673941754391909390368701128236913054</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023346, TC-023346 (step 2), TC-023346 (step 3)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>402171048308596966105365910669335893225928601667304</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023383</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>421410972473511722526268059605169328546262368661217</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023221</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>442080796747364139836392853973471280987437134552966</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023343, TC-023343 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>444354717835470750969362316836872750519201170397379</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023235</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>447600637678315708486665030920704728181110420707918</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023352</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>475865546914749311334537795467930847036708505420914</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023353, TC-023353 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>478521059301804498168281538427631971419135508304895</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023221 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>493091755956038780149824711762210124935038552082577</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023338</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>518185633648293399172328856145496293768586455726133</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023349, TC-023349 (step 2), TC-023349 (step 3)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>527254201184208946062639508350505468411368812870050</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023337, TC-023337 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>528311160255457202112775412123478579629267491961508</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-023236, TC-023238, TC-023239, TC-023240, TC-023242, TC-023243, TC-023247, TC-023248, TC-023249, TC-023262, TC-023263, TC-023265</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>549004797941208574627232523877763129445052761923160</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023258, TC-023258 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>557261988591498371059885797093739555508534535254100</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023347, TC-023347 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>564376690625034688674764890058390154040860344079068</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023391</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596195897457683766364499977383917501163986750279278</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023390, TC-023390 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596955733274846619723497951030856154790827140890439</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023389, TC-023389 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>613281969809824985326146150505240490531452925325175</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023327, TC-023328</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>616110154958427079707141135486756357011442428327508</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023334, TC-023334 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>636334205522334540424510528761025702777292645842023</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023252, TC-023252 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>644643918294594206351847632201318423159876562071501</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023404</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>650730054167241848067307198415217075326743682252116</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023259, TC-023259 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>658030381356665038742718878509908328253452582443753</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023227</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>658804248370000704307310637994137882212628499929891</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023388, TC-023392</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>660083626315446890616464904168608069265634174494365</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023386</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>678477590916264281942176695298140383832711994669590</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023350, TC-023350 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>687619783378354799671392012534181862750705634109815</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023330, TC-023330 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>725344484874906642972058156450086103359074603100504</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023254 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>781919073791823631118598164693424215905972421653279</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-023257, TC-023257 (step 2), TC-023257 (step 3), TC-023257 (step 4)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>808057997466145204872226659113082097108647348381900</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023260</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>812457885747442321329145509621001660863219974351819</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-023224, TC-023224 (step 2), TC-023224 (step 3), TC-023224 (step 4)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>814318907554664202020110651156292866197764085264753</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023250, TC-023250 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>816828763197710198134328425419283706715798469435003</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023332, TC-023332 (step 2), TC-023332 (step 3)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>821599182942837191902981934191808014005988241025775</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023333, TC-023333 (step 2)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>839022746263155951361052914161300384587693733063213</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-023200, TC-023202, TC-023203, TC-023204, TC-023206, TC-023207, TC-023211, TC-023212, TC-023213, TC-023214, TC-023215, TC-023216, TC-023230, TC-023232</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>884252383096849383141850603197304712981730115451690</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023251, TC-023251 (step 2)</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>894878808310166483485239523715580844848454676646897</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023348, TC-023348 (step 2)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>900809890716569669145888863339874901675172943002691</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023406, TC-023408</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>914208538716263392348019995663109308759421578075946</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023255, TC-023255 (step 2), TC-023255 (step 3)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>922297214502406600751921607408463331030670773432618</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023225, TC-023225 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>944137633727174967475834662644511424475190157115723</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023234</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>962670807380943323705547812844093770040537571609010</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023217, TC-023217 (step 2)</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>967601136907656285305642138552333136402687617857163</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023407</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>979467887903715076800983042935124426418063424776826</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023385, TC-023385 (step 2)</td></tr></tbody></table>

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

**96 test cases · 100 test data files** (92 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 96 · `needs_client_input` 96 · `requires_review` 96 · `blocked_verification` 96<br>**Example:** **TC-023200**<br>**Test case IDs:** TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023233, TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265..TC-023266, TC-023268..TC-023270, TC-023272..TC-023273, TC-023277..TC-023291, TC-023293..TC-023294, TC-023296..TC-023297, TC-023299..TC-023301, TC-023303..TC-023304, TC-023308..TC-023321, TC-023323..TC-023324, TC-023326<br>

<details><summary>All 96 test cases (ID - name)</summary>

• **TC-023200** (BR87_TS1_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023202 (BR87_TS1_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023203 (BR87_TS1_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023204 (BR87_TS1_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023206 (BR87_TS1_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023207 (BR87_TS1_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023211 (BR87_TS1_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023212 (BR87_TS1_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023213 (BR87_TS1_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023214 (BR87_TS1_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023215 (BR87_TS1_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023216 (BR87_TS1_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-023217 (BR87_TS1_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023218 (BR87_TS1_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023219 (BR87_TS1_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023220 (BR87_TS1_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023221 (BR87_TS1_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023222 (BR87_TS1_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023223 (BR87_TS1_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023224 (BR87_TS1_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023225 (BR87_TS1_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023226 (BR87_TS1_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023227 (BR87_TS1_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023230 (BR87_TS1_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023232 (BR87_TS1_TC25) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023233 (BR87_TS1_TC26) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023236 (BR87_TS2_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023238 (BR87_TS2_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023239 (BR87_TS2_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023240 (BR87_TS2_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023242 (BR87_TS2_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023243 (BR87_TS2_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023247 (BR87_TS2_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023248 (BR87_TS2_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023249 (BR87_TS2_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023250 (BR87_TS2_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023251 (BR87_TS2_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023252 (BR87_TS2_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023253 (BR87_TS2_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023254 (BR87_TS2_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023255 (BR87_TS2_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023256 (BR87_TS2_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023257 (BR87_TS2_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023258 (BR87_TS2_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023259 (BR87_TS2_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023260 (BR87_TS2_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023262 (BR87_TS2_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023263 (BR87_TS2_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023265 (BR87_TS2_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023266 (BR87_TS3_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023268 (BR87_TS3_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023269 (BR87_TS3_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023270 (BR87_TS3_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023272 (BR87_TS3_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023273 (BR87_TS3_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023277 (BR87_TS3_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023278 (BR87_TS3_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023279 (BR87_TS3_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023280 (BR87_TS3_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-023281 (BR87_TS3_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023282 (BR87_TS3_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023283 (BR87_TS3_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023284 (BR87_TS3_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023285 (BR87_TS3_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023286 (BR87_TS3_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023287 (BR87_TS3_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023288 (BR87_TS3_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023289 (BR87_TS3_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023290 (BR87_TS3_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023291 (BR87_TS3_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023293 (BR87_TS3_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023294 (BR87_TS3_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023296 (BR87_TS3_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023297 (BR87_TS4_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023299 (BR87_TS4_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023300 (BR87_TS4_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023301 (BR87_TS4_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023303 (BR87_TS4_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023304 (BR87_TS4_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023308 (BR87_TS4_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023309 (BR87_TS4_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023310 (BR87_TS4_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023311 (BR87_TS4_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023312 (BR87_TS4_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023313 (BR87_TS4_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023314 (BR87_TS4_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023315 (BR87_TS4_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023316 (BR87_TS4_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023317 (BR87_TS4_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023318 (BR87_TS4_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023319 (BR87_TS4_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023320 (BR87_TS4_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023321 (BR87_TS4_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023323 (BR87_TS4_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023324 (BR87_TS4_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023326 (BR87_TS4_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-023200** (BR87_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "245276405532428267240229",
      "CardDiscretionaryBlockData": "839022746263155951361052914161300384587693733063213",
      "EncryptedPINBlockData": "6D6B65A6CE25B5AE090A6C6EC0C2F7BD4659",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232001",
      "ApprovalNumber": "GZCW4J",  // ❌ ACTUAL "GZCW4J" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2869186354",
      "JobNumber": "7649174916",
      "DriverIdentificationNumber": "4400130913",
      "FleetEmployeeNumber": "6965194283",
      "License": "5754979245",
      "JobID": "811783535166",
      "Department": "107656852161",
      "CustomerData": "329102626318",
      "UserID": "906999186917",
      "VehicleID": "77794918",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `GZCW4J` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 100 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0ZQ1OJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023258</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1PQAV3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023316</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2XA7R2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023318</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4STPQU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023281</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4ZFDYL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023286</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>55JXKN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023220</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>69E2OI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023257</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6YA2ZM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023313</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9BDD4S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023219</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9F4HLM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023218</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9FTL74</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023259</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A0NHG8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023320</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A9AUUA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023286 (step 3)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ABQT0I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023250</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B949AG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023255 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BUKW0Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023316 (step 3)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BYIKBJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023252</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C1E2U9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023283</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CQF9MJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023226</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DC0V50</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023225</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DG9421</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023256</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E8UEQI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023224</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EB1U52</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023255</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F1DLWT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023217</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GBEBA3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023221</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GZCW4J</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-023200, TC-023202, TC-023203, TC-023204, TC-023206, TC-023207, TC-023211, TC-023212, TC-023213, TC-023214, TC-023215, TC-023216, TC-023230, TC-023232, TC-023233</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H8EIDY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023222 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J4L4PJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023251</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J7KBLM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023312</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JR7QU7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023223</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K440HH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023319</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KIMLY9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023287</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LFPEK5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023291</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LV0Z0A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023311</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M7JXO1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023285</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NDP31T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023222</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O995L2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023289</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OP9SB2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023227</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PM2RX3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023317</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RKLFAR</code></td><td>(not populated on an original Purchase request)</td><td>13</td><td>TC-023266, TC-023268, TC-023269, TC-023270, TC-023272, TC-023273, TC-023277, TC-023278, TC-023279, TC-023280, TC-023293, TC-023294, TC-023296</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SXIOPL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023284</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TCNLTV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023290</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V2MCCV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023253</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V3LYLQ</code></td><td>(not populated on an original Purchase request)</td><td>12</td><td>TC-023297, TC-023299, TC-023300, TC-023301, TC-023303, TC-023304, TC-023308, TC-023309, TC-023310, TC-023323, TC-023324, TC-023326</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V4PT2O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023260</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WG4FIL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023288</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WNW3VU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023321</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X9SQVL</code></td><td>(not populated on an original Purchase request)</td><td>12</td><td>TC-023236, TC-023238, TC-023239, TC-023240, TC-023242, TC-023243, TC-023247, TC-023248, TC-023249, TC-023262, TC-023263, TC-023265</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XOGWZM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023282</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YUNKVB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023254</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZR33WI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023314</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZTK58K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023315</td></tr></tbody></table>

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

**36 test cases · 36 test data files** (36 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 36 · `needs_client_input` 36 · `requires_review` 36 · `blocked_verification` 36<br>**Example:** **TC-023225**<br>**Test case IDs:** TC-023225..TC-023227, TC-023258..TC-023260, TC-023289..TC-023291, TC-023319..TC-023321, TC-023336..TC-023338, TC-023350..TC-023352, TC-023364..TC-023366, TC-023378..TC-023380, TC-023385..TC-023386, TC-023390..TC-023391, TC-023395..TC-023396, TC-023400..TC-023401, TC-023404, TC-023407, TC-023410, TC-023413<br>

<details><summary>All 36 test cases (ID - name)</summary>

• **TC-023225** (BR87_TS1_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023226 (BR87_TS1_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023227 (BR87_TS1_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023258 (BR87_TS2_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023259 (BR87_TS2_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023260 (BR87_TS2_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023289 (BR87_TS3_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023290 (BR87_TS3_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023291 (BR87_TS3_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023319 (BR87_TS4_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023320 (BR87_TS4_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023321 (BR87_TS4_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023336 (BR87_TS5_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023337 (BR87_TS5_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023338 (BR87_TS5_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023350 (BR87_TS6_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023351 (BR87_TS6_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023352 (BR87_TS6_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023364 (BR87_TS7_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023365 (BR87_TS7_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023366 (BR87_TS7_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023378 (BR87_TS8_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023379 (BR87_TS8_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023380 (BR87_TS8_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023385 (BR87_TS9_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023386 (BR87_TS9_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023390 (BR87_TS10_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023391 (BR87_TS10_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023395 (BR87_TS11_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023396 (BR87_TS11_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023400 (BR87_TS12_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023401 (BR87_TS12_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023404 (BR87_TS13_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023407 (BR87_TS14_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023410 (BR87_TS15_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023413 (BR87_TS16_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-023225** (BR87_TS1_TC21) · Positive · running_total<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023225.step1.purchase.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023225.step1.purchase.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "677637228338775569522675",
      "CardDiscretionaryBlockData": "922297214502406600751921607408463331030670773432618",
      "EncryptedPINBlockData": "B4AB3575A5899E94B2340526A063D73014E3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232251",
      "ApprovalNumber": "DC0V50",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5239314847",
      "JobNumber": "9110509630",
      "DriverIdentificationNumber": "1328731279",
      "FleetEmployeeNumber": "1425563368",
      "License": "9214860407",
      "JobID": "916442881611",
      "Department": "370365911469",
      "CustomerData": "773191045487",
      "UserID": "148410611032",
      "VehicleID": "78451241",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-023225.step2.reversal.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023225.step2.reversal.json>))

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
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "677637228338775569522675",
      "CardDiscretionaryBlockData": "922297214502406600751921607408463331030670773432618",
      "EncryptedPINBlockData": "9CA5B8C7CF2D36299811D316DB092467226B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232251",
      "ApprovalNumber": "7Q10VW",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8232116084",
      "JobNumber": "2606481394",
      "DriverIdentificationNumber": "6244022930",
      "FleetEmployeeNumber": "7500278314",
      "License": "7382770051",
      "JobID": "639605398053",
      "Department": "111234146816",
      "CustomerData": "574169798576",
      "UserID": "325940908812",
      "VehicleID": "87192320",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-023225.step3.totals.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023225.step3.totals.json>))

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
      "HardwareVersion": "WE6FZPPT",
      "SoftwareVersion": "X3BQ9DEL",
      "FirmwareVersion": "LGAESANA",
      "SequenceNumber": "232252",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-023225.step3.totals.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023225.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 36 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>36</td><td>TC-023225 (step 3), TC-023226 (step 3), TC-023227 (step 2), TC-023258 (step 3), TC-023259 (step 3), TC-023260 (step 2), TC-023289 (step 3), TC-023290 (step 3), TC-023291 (step 2), TC-023319 (step 3), TC-023320 (step 3), TC-023321 (step 2), TC-023336 (step 3), TC-023337 (step 3), TC-023338 (step 2), TC-023350 (step 3), TC-023351 (step 3), TC-023352 (step 2), TC-023364 (step 3), TC-023365 (step 3), TC-023366 (step 2), TC-023378 (step 3), TC-023379 (step 3), TC-023380 (step 2), TC-023385 (step 3), TC-023386 (step 2), TC-023390 (step 3), TC-023391 (step 2), TC-023395 (step 3), TC-023396 (step 2), TC-023400 (step 3), TC-023401 (step 2), TC-023404 (step 2), TC-023407 (step 2), TC-023410 (step 2), TC-023413 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 5: Product amounts do not add up to the Standard Message amounts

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 12 · `requires_review` 12 · `blocked_verification` 12<br>**Example:** **TC-023219**<br>**Test case IDs:** TC-023219..TC-023221, TC-023252..TC-023254, TC-023283..TC-023285, TC-023313..TC-023315<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-023219** (BR87_TS1_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023220 (BR87_TS1_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023221 (BR87_TS1_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023252 (BR87_TS2_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023253 (BR87_TS2_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023254 (BR87_TS2_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023283 (BR87_TS3_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023284 (BR87_TS3_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023285 (BR87_TS3_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023313 (BR87_TS4_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023314 (BR87_TS4_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023315 (BR87_TS4_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-023219** (BR87_TS1_TC15) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023219.step1.purchase.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023219.step1.purchase.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "226390638189292063262717",
      "CardDiscretionaryBlockData": "001421397326505025232923237586894844612408208351521",
      "EncryptedPINBlockData": "BE2771325B7BE853F0887118F9BD987F1143",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232191",
      "ApprovalNumber": "9BDD4S",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8640441227",
      "JobNumber": "5873909774",
      "DriverIdentificationNumber": "6753896697",
      "FleetEmployeeNumber": "8231125563",
      "License": "3604719652",
      "JobID": "745634027424",
      "Department": "738078076725",
      "CustomerData": "728587892192",
      "UserID": "391351953813",
      "VehicleID": "77227540",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-023219.step2.void.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023219.step2.void.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "164",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "226390638189292063262717",
      "CardDiscretionaryBlockData": "001421397326505025232923237586894844612408208351521",
      "EncryptedPINBlockData": "DBAD5D0894FB34F649D0995AAA522180B03B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232191",
      "ApprovalNumber": "SF68OY",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8542122739",
      "JobNumber": "1101244948",
      "DriverIdentificationNumber": "9585028190",
      "FleetEmployeeNumber": "7124024668",
      "License": "6033701435",
      "JobID": "433867154668",
      "Department": "129494937188",
      "CustomerData": "310117392808",
      "UserID": "479712297170",
      "VehicleID": "43765475",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "027",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "2750",
      "ProductAmount": "750"  // ❌ ACTUAL "750" → ✅ EXPECTED: 753  [D-PRD-008]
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-023219.step2.void.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023219.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>12</td><td>TC-023219 (step 2), TC-023220 (step 2), TC-023221 (step 2), TC-023252 (step 2), TC-023253 (step 2), TC-023254 (step 2), TC-023283 (step 2), TC-023284 (step 2), TC-023285 (step 2), TC-023313 (step 2), TC-023314 (step 2), TC-023315 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4 · `blocked_verification` 4<br>**Example:** **TC-023232**<br>**Test case IDs:** TC-023232, TC-023265, TC-023296, TC-023326<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-023232** (BR87_TS1_TC25) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023265 (BR87_TS2_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023296 (BR87_TS3_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023326 (BR87_TS4_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-023232** (BR87_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023232.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023232.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "245276405532428267240229",
      "CardDiscretionaryBlockData": "839022746263155951361052914161300384587693733063213",
      "EncryptedPINBlockData": "6D6B65A6CE25B5AE090A6C6EC0C2F7BD4659",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232321",
      "ApprovalNumber": "GZCW4J",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2869186354",
      "JobNumber": "7649174916",
      "DriverIdentificationNumber": "4400130913",
      "FleetEmployeeNumber": "6965194283",
      "License": "5754979245",
      "JobID": "811783535166",
      "Department": "107656852161",
      "CustomerData": "329102626318",
      "UserID": "906999186917",
      "VehicleID": "77794918",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
          "VariableInformation": "9955"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-023232.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023232.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-023232, TC-023265, TC-023296, TC-023326</td></tr></tbody></table>

</details>

---

## Defect 7: Transaction type not supported for EBT processing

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

**47 test cases · 0 test data files** (47 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 47 · `needs_client_input` 47 · `requires_review` 47 · `blocked_verification` 47<br>**Example:** **TC-023327**<br>**Test case IDs:** TC-023233..TC-023235, TC-023327..TC-023334, TC-023336..TC-023338, TC-023341..TC-023348, TC-023350..TC-023352, TC-023355..TC-023362, TC-023364..TC-023366, TC-023369..TC-023376, TC-023378..TC-023380<br>

<details><summary>All 47 test cases (ID - name)</summary>

• TC-023233 (BR87_TS1_TC26) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023234 (BR87_TS1_TC27) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023235 (BR87_TS1_TC28) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-023327** (BR87_TS5_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-023328 (BR87_TS5_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-023329 (BR87_TS5_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-023330 (BR87_TS5_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-023331 (BR87_TS5_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023332 (BR87_TS5_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023333 (BR87_TS5_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-023334 (BR87_TS5_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-023336 (BR87_TS5_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023337 (BR87_TS5_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023338 (BR87_TS5_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023341 (BR87_TS6_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-023342 (BR87_TS6_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023343 (BR87_TS6_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023344 (BR87_TS6_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023345 (BR87_TS6_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023346 (BR87_TS6_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023347 (BR87_TS6_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023348 (BR87_TS6_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023350 (BR87_TS6_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023351 (BR87_TS6_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023352 (BR87_TS6_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023355 (BR87_TS7_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-023356 (BR87_TS7_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023357 (BR87_TS7_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023358 (BR87_TS7_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023359 (BR87_TS7_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023360 (BR87_TS7_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023361 (BR87_TS7_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023362 (BR87_TS7_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023364 (BR87_TS7_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023365 (BR87_TS7_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023366 (BR87_TS7_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023369 (BR87_TS8_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-023370 (BR87_TS8_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023371 (BR87_TS8_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023372 (BR87_TS8_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023373 (BR87_TS8_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023374 (BR87_TS8_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023375 (BR87_TS8_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023376 (BR87_TS8_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023378 (BR87_TS8_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023379 (BR87_TS8_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023380 (BR87_TS8_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-023327** (BR87_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for EBT processing  [D-PRG-009]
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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-023327.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023327.json>))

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
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "716863640816532267668131",
      "CardDiscretionaryBlockData": "613281969809824985326146150505240490531452925325175",
      "EncryptedPINBlockData": "AE2853A85333D5CB26FAA655BA67F23D94B9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "233271",
      "ApprovalNumber": "EYBN1S",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2235189215",
      "JobNumber": "7517609942",
      "DriverIdentificationNumber": "9973370805",
      "FleetEmployeeNumber": "6589744222",
      "License": "2355951857",
      "JobID": "931533446722",
      "Department": "349162330721",
      "CustomerData": "106287598509",
      "UserID": "518808784498",
      "VehicleID": "77684093",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/acs_wic_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 55 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>44</td><td>TC-023327, TC-023328, TC-023329, TC-023330, TC-023331, TC-023332, TC-023333, TC-023334, TC-023336, TC-023337, TC-023338, TC-023341, TC-023342, TC-023343, TC-023344, TC-023345, TC-023346, TC-023347, TC-023348, TC-023350, TC-023351, TC-023352, TC-023355, TC-023356, TC-023357, TC-023358, TC-023359, TC-023360, TC-023361, TC-023362, TC-023364, TC-023365, TC-023366, TC-023369, TC-023370, TC-023371, TC-023372, TC-023373, TC-023374, TC-023375, TC-023376, TC-023378, TC-023379, TC-023380</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023233</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023235</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023234</td></tr><tr><td>5</td><td><code>/tx_legs/1/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>8</td><td>TC-023329, TC-023336, TC-023343, TC-023350, TC-023357, TC-023364, TC-023371, TC-023378</td></tr></tbody></table>

</details>

---

## Defect 8: Fuel product amounts do not add up to the Fuel Purchase Amount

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

**183 test cases · 283 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183<br>**Example:** **TC-023200**<br>**Test case IDs:** TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265..TC-023266, TC-023268..TC-023270, TC-023272..TC-023273, TC-023277..TC-023291, TC-023293..TC-023294, TC-023296..TC-023297, TC-023299..TC-023301, TC-023303..TC-023304, TC-023308..TC-023321, TC-023323..TC-023324, TC-023326..TC-023339, TC-023341..TC-023386, TC-023388..TC-023404, TC-023406..TC-023414<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-023200** (BR87_TS1_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023202 (BR87_TS1_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023203 (BR87_TS1_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023204 (BR87_TS1_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023206 (BR87_TS1_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023207 (BR87_TS1_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023211 (BR87_TS1_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023212 (BR87_TS1_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023213 (BR87_TS1_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023214 (BR87_TS1_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023215 (BR87_TS1_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023216 (BR87_TS1_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-023217 (BR87_TS1_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023218 (BR87_TS1_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023219 (BR87_TS1_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023220 (BR87_TS1_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023221 (BR87_TS1_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023222 (BR87_TS1_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023223 (BR87_TS1_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023224 (BR87_TS1_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023225 (BR87_TS1_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023226 (BR87_TS1_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023227 (BR87_TS1_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023230 (BR87_TS1_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023232 (BR87_TS1_TC25) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023233 (BR87_TS1_TC26) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023234 (BR87_TS1_TC27) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023235 (BR87_TS1_TC28) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023236 (BR87_TS2_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023238 (BR87_TS2_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023239 (BR87_TS2_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023240 (BR87_TS2_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023242 (BR87_TS2_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023243 (BR87_TS2_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023247 (BR87_TS2_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023248 (BR87_TS2_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023249 (BR87_TS2_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023250 (BR87_TS2_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023251 (BR87_TS2_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023252 (BR87_TS2_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023253 (BR87_TS2_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023254 (BR87_TS2_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023255 (BR87_TS2_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023256 (BR87_TS2_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023257 (BR87_TS2_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023258 (BR87_TS2_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023259 (BR87_TS2_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023260 (BR87_TS2_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023262 (BR87_TS2_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023263 (BR87_TS2_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023265 (BR87_TS2_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023266 (BR87_TS3_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023268 (BR87_TS3_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023269 (BR87_TS3_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023270 (BR87_TS3_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023272 (BR87_TS3_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023273 (BR87_TS3_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023277 (BR87_TS3_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023278 (BR87_TS3_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023279 (BR87_TS3_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023280 (BR87_TS3_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-023281 (BR87_TS3_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023282 (BR87_TS3_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023283 (BR87_TS3_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023284 (BR87_TS3_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023285 (BR87_TS3_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023286 (BR87_TS3_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023287 (BR87_TS3_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023288 (BR87_TS3_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023289 (BR87_TS3_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023290 (BR87_TS3_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023291 (BR87_TS3_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023293 (BR87_TS3_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023294 (BR87_TS3_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023296 (BR87_TS3_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023297 (BR87_TS4_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023299 (BR87_TS4_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023300 (BR87_TS4_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023301 (BR87_TS4_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023303 (BR87_TS4_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023304 (BR87_TS4_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023308 (BR87_TS4_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023309 (BR87_TS4_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023310 (BR87_TS4_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023311 (BR87_TS4_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023312 (BR87_TS4_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023313 (BR87_TS4_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023314 (BR87_TS4_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023315 (BR87_TS4_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023316 (BR87_TS4_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023317 (BR87_TS4_TC16) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023318 (BR87_TS4_TC17) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023319 (BR87_TS4_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023320 (BR87_TS4_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023321 (BR87_TS4_TC20) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023323 (BR87_TS4_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023324 (BR87_TS4_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023326 (BR87_TS4_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023327 (BR87_TS5_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-023328 (BR87_TS5_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-023329 (BR87_TS5_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-023330 (BR87_TS5_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-023331 (BR87_TS5_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023332 (BR87_TS5_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023333 (BR87_TS5_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-023334 (BR87_TS5_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-023335 (BR87_TS5_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-023336 (BR87_TS5_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023337 (BR87_TS5_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023338 (BR87_TS5_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023339 (BR87_TS5_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-023341 (BR87_TS6_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-023342 (BR87_TS6_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023343 (BR87_TS6_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023344 (BR87_TS6_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023345 (BR87_TS6_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023346 (BR87_TS6_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023347 (BR87_TS6_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023348 (BR87_TS6_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023349 (BR87_TS6_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023350 (BR87_TS6_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023351 (BR87_TS6_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023352 (BR87_TS6_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023353 (BR87_TS6_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023354 (BR87_TS6_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023355 (BR87_TS7_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-023356 (BR87_TS7_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023357 (BR87_TS7_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023358 (BR87_TS7_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023359 (BR87_TS7_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023360 (BR87_TS7_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023361 (BR87_TS7_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023362 (BR87_TS7_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023363 (BR87_TS7_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023364 (BR87_TS7_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023365 (BR87_TS7_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023366 (BR87_TS7_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023367 (BR87_TS7_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023368 (BR87_TS7_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023369 (BR87_TS8_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-023370 (BR87_TS8_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023371 (BR87_TS8_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023372 (BR87_TS8_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023373 (BR87_TS8_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023374 (BR87_TS8_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023375 (BR87_TS8_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023376 (BR87_TS8_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023377 (BR87_TS8_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023378 (BR87_TS8_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023379 (BR87_TS8_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023380 (BR87_TS8_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023381 (BR87_TS8_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023382 (BR87_TS8_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023383 (BR87_TS9_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-023384 (BR87_TS9_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023385 (BR87_TS9_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023386 (BR87_TS9_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023388 (BR87_TS10_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023389 (BR87_TS10_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023390 (BR87_TS10_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023391 (BR87_TS10_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023392 (BR87_TS10_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023393 (BR87_TS11_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023394 (BR87_TS11_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023395 (BR87_TS11_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023396 (BR87_TS11_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023397 (BR87_TS11_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023398 (BR87_TS12_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023399 (BR87_TS12_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023400 (BR87_TS12_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023401 (BR87_TS12_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023402 (BR87_TS12_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023403 (BR87_TS13_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-023404 (BR87_TS13_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023406 (BR87_TS14_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-023407 (BR87_TS14_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023408 (BR87_TS14_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023409 (BR87_TS15_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-023410 (BR87_TS15_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023411 (BR87_TS15_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023412 (BR87_TS16_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-023413 (BR87_TS16_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023414 (BR87_TS16_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-023200** (BR87_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "245276405532428267240229",
      "CardDiscretionaryBlockData": "839022746263155951361052914161300384587693733063213",
      "EncryptedPINBlockData": "6D6B65A6CE25B5AE090A6C6EC0C2F7BD4659",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232001",
      "ApprovalNumber": "GZCW4J",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2869186354",
      "JobNumber": "7649174916",
      "DriverIdentificationNumber": "4400130913",
      "FleetEmployeeNumber": "6965194283",
      "License": "5754979245",
      "JobID": "811783535166",
      "Department": "107656852161",
      "CustomerData": "329102626318",
      "UserID": "906999186917",
      "VehicleID": "77794918",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"  // ❌ ACTUAL "1503" → ✅ EXPECTED: 1  [D-PRD-009]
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-023200.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023200.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 283 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>264</td><td>TC-023200, TC-023202, TC-023203, TC-023204, TC-023206, TC-023207, TC-023211, TC-023212, TC-023213, TC-023214, TC-023215, TC-023216, TC-023217, TC-023217 (step 2), TC-023218, TC-023218 (step 2), TC-023219, TC-023220, TC-023221, TC-023222, TC-023222 (step 2), TC-023222 (step 3), TC-023223, TC-023223 (step 2), TC-023224, TC-023224 (step 2), TC-023224 (step 3), TC-023224 (step 4), TC-023225, TC-023225 (step 2), TC-023226, TC-023226 (step 2), TC-023227, TC-023230, TC-023232, TC-023233, TC-023234, TC-023235, TC-023236, TC-023238, TC-023239, TC-023240, TC-023242, TC-023243, TC-023247, TC-023248, TC-023249, TC-023250, TC-023250 (step 2), TC-023251, TC-023251 (step 2), TC-023252, TC-023253, TC-023254, TC-023255, TC-023255 (step 2), TC-023255 (step 3), TC-023256, TC-023256 (step 2), TC-023257, TC-023257 (step 2), TC-023257 (step 3), TC-023257 (step 4), TC-023258, TC-023258 (step 2), TC-023259, TC-023259 (step 2), TC-023260, TC-023262, TC-023263, TC-023265, TC-023266, TC-023268, TC-023269, TC-023270, TC-023272, TC-023273, TC-023277, TC-023278, TC-023279, TC-023280, TC-023281, TC-023281 (step 2), TC-023282, TC-023282 (step 2), TC-023283, TC-023284, TC-023285, TC-023286, TC-023286 (step 2), TC-023286 (step 3), TC-023287, TC-023287 (step 2), TC-023288, TC-023288 (step 2), TC-023288 (step 3), TC-023288 (step 4), TC-023289, TC-023289 (step 2), TC-023290, TC-023290 (step 2), TC-023291, TC-023293, TC-023294, TC-023296, TC-023297, TC-023299, TC-023300, TC-023301, TC-023303, TC-023304, TC-023308, TC-023309, TC-023310, TC-023311, TC-023311 (step 2), TC-023312, TC-023312 (step 2), TC-023313, TC-023314, TC-023315, TC-023316, TC-023316 (step 2), TC-023316 (step 3), TC-023317, TC-023317 (step 2), TC-023318, TC-023318 (step 2), TC-023318 (step 3), TC-023318 (step 4), TC-023319, TC-023319 (step 2), TC-023320, TC-023320 (step 2), TC-023321, TC-023323, TC-023324, TC-023326, TC-023327, TC-023328, TC-023329, TC-023329 (step 2), TC-023330, TC-023330 (step 2), TC-023331, TC-023331 (step 2), TC-023331 (step 3), TC-023332, TC-023332 (step 2), TC-023332 (step 3), TC-023333, TC-023334, TC-023335, TC-023335 (step 2), TC-023335 (step 3), TC-023336, TC-023336 (step 2), TC-023337, TC-023337 (step 2), TC-023338, TC-023339, TC-023339 (step 2), TC-023341, TC-023342, TC-023343, TC-023343 (step 2), TC-023344, TC-023344 (step 2), TC-023345, TC-023345 (step 2), TC-023345 (step 3), TC-023346, TC-023346 (step 2), TC-023346 (step 3), TC-023347, TC-023348, TC-023349, TC-023349 (step 2), TC-023349 (step 3), TC-023350, TC-023350 (step 2), TC-023351, TC-023351 (step 2), TC-023352, TC-023353, TC-023353 (step 2), TC-023354, TC-023355, TC-023356, TC-023357, TC-023357 (step 2), TC-023358, TC-023358 (step 2), TC-023359, TC-023359 (step 2), TC-023359 (step 3), TC-023360, TC-023360 (step 2), TC-023360 (step 3), TC-023361, TC-023362, TC-023363, TC-023363 (step 2), TC-023363 (step 3), TC-023364, TC-023364 (step 2), TC-023365, TC-023365 (step 2), TC-023366, TC-023367, TC-023367 (step 2), TC-023368, TC-023369, TC-023370, TC-023371, TC-023371 (step 2), TC-023372, TC-023372 (step 2), TC-023373, TC-023373 (step 2), TC-023373 (step 3), TC-023374, TC-023374 (step 2), TC-023374 (step 3), TC-023375, TC-023376, TC-023377, TC-023377 (step 2), TC-023377 (step 3), TC-023378, TC-023378 (step 2), TC-023379, TC-023379 (step 2), TC-023380, TC-023381, TC-023381 (step 2), TC-023382, TC-023383, TC-023384, TC-023384 (step 2), TC-023385, TC-023385 (step 2), TC-023386, TC-023388, TC-023389, TC-023389 (step 2), TC-023390, TC-023390 (step 2), TC-023391, TC-023392, TC-023393, TC-023394, TC-023394 (step 2), TC-023395, TC-023395 (step 2), TC-023396, TC-023397, TC-023398, TC-023399, TC-023399 (step 2), TC-023400, TC-023400 (step 2), TC-023401, TC-023402</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-023333 (step 2), TC-023347 (step 2), TC-023361 (step 2), TC-023375 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>4</code></td><td>1</td><td>11</td><td>TC-023403, TC-023404, TC-023406, TC-023407, TC-023408, TC-023409, TC-023410, TC-023411, TC-023412, TC-023413, TC-023414</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-023334 (step 2), TC-023348 (step 2), TC-023362 (step 2), TC-023376 (step 2)</td></tr></tbody></table>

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

**100 test cases · 128 test data files** (83 positive / 17 negative)<br>**DEV status of these test cases:** `pending_sme` 100 · `needs_client_input` 100 · `requires_review` 100 · `blocked_verification` 100<br>**Example:** **TC-023327**<br>**Test case IDs:** TC-023217, TC-023219, TC-023225, TC-023233..TC-023235, TC-023250, TC-023252, TC-023258, TC-023281, TC-023283, TC-023289, TC-023311, TC-023313, TC-023319, TC-023327..TC-023339, TC-023341..TC-023386, TC-023388..TC-023404, TC-023406..TC-023414<br>

<details><summary>All 100 test cases (ID - name)</summary>

• TC-023217 (BR87_TS1_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023219 (BR87_TS1_TC15) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023225 (BR87_TS1_TC21) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023233 (BR87_TS1_TC26) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023234 (BR87_TS1_TC27) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023235 (BR87_TS1_TC28) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023250 (BR87_TS2_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023252 (BR87_TS2_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023258 (BR87_TS2_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023281 (BR87_TS3_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023283 (BR87_TS3_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023289 (BR87_TS3_TC19) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023311 (BR87_TS4_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023313 (BR87_TS4_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023319 (BR87_TS4_TC18) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-023327** (BR87_TS5_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-023328 (BR87_TS5_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-023329 (BR87_TS5_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-023330 (BR87_TS5_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-023331 (BR87_TS5_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023332 (BR87_TS5_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023333 (BR87_TS5_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-023334 (BR87_TS5_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-023335 (BR87_TS5_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-023336 (BR87_TS5_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023337 (BR87_TS5_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023338 (BR87_TS5_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023339 (BR87_TS5_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-023341 (BR87_TS6_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-023342 (BR87_TS6_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023343 (BR87_TS6_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023344 (BR87_TS6_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023345 (BR87_TS6_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023346 (BR87_TS6_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023347 (BR87_TS6_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023348 (BR87_TS6_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023349 (BR87_TS6_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023350 (BR87_TS6_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023351 (BR87_TS6_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023352 (BR87_TS6_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023353 (BR87_TS6_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023354 (BR87_TS6_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023355 (BR87_TS7_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-023356 (BR87_TS7_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023357 (BR87_TS7_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023358 (BR87_TS7_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023359 (BR87_TS7_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023360 (BR87_TS7_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023361 (BR87_TS7_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023362 (BR87_TS7_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023363 (BR87_TS7_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023364 (BR87_TS7_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023365 (BR87_TS7_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023366 (BR87_TS7_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023367 (BR87_TS7_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023368 (BR87_TS7_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023369 (BR87_TS8_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-023370 (BR87_TS8_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023371 (BR87_TS8_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023372 (BR87_TS8_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023373 (BR87_TS8_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023374 (BR87_TS8_TC6) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023375 (BR87_TS8_TC7) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023376 (BR87_TS8_TC8) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023377 (BR87_TS8_TC9) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-023378 (BR87_TS8_TC10) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023379 (BR87_TS8_TC11) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023380 (BR87_TS8_TC12) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023381 (BR87_TS8_TC13) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-023382 (BR87_TS8_TC14) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-023383 (BR87_TS9_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-023384 (BR87_TS9_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023385 (BR87_TS9_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023386 (BR87_TS9_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023388 (BR87_TS10_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023389 (BR87_TS10_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023390 (BR87_TS10_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023391 (BR87_TS10_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023392 (BR87_TS10_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023393 (BR87_TS11_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023394 (BR87_TS11_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023395 (BR87_TS11_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023396 (BR87_TS11_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023397 (BR87_TS11_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023398 (BR87_TS12_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023399 (BR87_TS12_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023400 (BR87_TS12_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023401 (BR87_TS12_TC4) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023402 (BR87_TS12_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023403 (BR87_TS13_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-023404 (BR87_TS13_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023406 (BR87_TS14_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-023407 (BR87_TS14_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023408 (BR87_TS14_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023409 (BR87_TS15_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-023410 (BR87_TS15_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023411 (BR87_TS15_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023412 (BR87_TS16_TC1) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-023413 (BR87_TS16_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023414 (BR87_TS16_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-023327** (BR87_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-023327.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023327.json>))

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
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "716863640816532267668131",
      "CardDiscretionaryBlockData": "613281969809824985326146150505240490531452925325175",
      "EncryptedPINBlockData": "AE2853A85333D5CB26FAA655BA67F23D94B9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "233271",
      "ApprovalNumber": "EYBN1S",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2235189215",
      "JobNumber": "7517609942",
      "DriverIdentificationNumber": "9973370805",
      "FleetEmployeeNumber": "6589744222",
      "License": "2355951857",
      "JobID": "931533446722",
      "Department": "349162330721",
      "CustomerData": "106287598509",
      "UserID": "518808784498",
      "VehicleID": "77684093",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-023327.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023327.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 128 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>128</td><td>TC-023217 (step 2), TC-023219 (step 2), TC-023225 (step 2), TC-023233, TC-023234, TC-023235, TC-023250 (step 2), TC-023252 (step 2), TC-023258 (step 2), TC-023281 (step 2), TC-023283 (step 2), TC-023289 (step 2), TC-023311 (step 2), TC-023313 (step 2), TC-023319 (step 2), TC-023327, TC-023328, TC-023329, TC-023329 (step 2), TC-023330, TC-023331, TC-023331 (step 3), TC-023332, TC-023333, TC-023334, TC-023335, TC-023335 (step 2), TC-023335 (step 3), TC-023336, TC-023336 (step 2), TC-023337, TC-023338, TC-023339, TC-023341, TC-023342, TC-023343, TC-023343 (step 2), TC-023344, TC-023345, TC-023345 (step 3), TC-023346, TC-023347, TC-023348, TC-023349, TC-023349 (step 2), TC-023349 (step 3), TC-023350, TC-023350 (step 2), TC-023351, TC-023352, TC-023353, TC-023354, TC-023355, TC-023356, TC-023357, TC-023357 (step 2), TC-023358, TC-023359, TC-023359 (step 3), TC-023360, TC-023361, TC-023362, TC-023363, TC-023363 (step 2), TC-023363 (step 3), TC-023364, TC-023364 (step 2), TC-023365, TC-023366, TC-023367, TC-023368, TC-023369, TC-023370, TC-023371, TC-023371 (step 2), TC-023372, TC-023373, TC-023373 (step 3), TC-023374, TC-023375, TC-023376, TC-023377, TC-023377 (step 2), TC-023377 (step 3), TC-023378, TC-023378 (step 2), TC-023379, TC-023380, TC-023381, TC-023382, TC-023383, TC-023384, TC-023384 (step 2), TC-023385, TC-023385 (step 2), TC-023386, TC-023388, TC-023389, TC-023389 (step 2), TC-023390, TC-023390 (step 2), TC-023391, TC-023392, TC-023393, TC-023394, TC-023394 (step 2), TC-023395, TC-023395 (step 2), TC-023396, TC-023397, TC-023398, TC-023399, TC-023399 (step 2), TC-023400, TC-023400 (step 2), TC-023401, TC-023402, TC-023403, TC-023404, TC-023406, TC-023407, TC-023408, TC-023409, TC-023410, TC-023411, TC-023412, TC-023413, TC-023414</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4 · `blocked_verification` 4<br>**Example:** **TC-023230**<br>**Test case IDs:** TC-023230, TC-023263, TC-023294, TC-023324<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-023230** (BR87_TS1_TC24) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023263 (BR87_TS2_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023294 (BR87_TS3_TC23) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023324 (BR87_TS4_TC22) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-023230** (BR87_TS1_TC24) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023230.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023230.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "245276405532428267240229",
      "CardDiscretionaryBlockData": "839022746263155951361052914161300384587693733063213",
      "EncryptedPINBlockData": "6D6B65A6CE25B5AE090A6C6EC0C2F7BD4659",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232301",
      "ApprovalNumber": "GZCW4J",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2869186354",
      "JobNumber": "7649174916",
      "DriverIdentificationNumber": "4400130913",
      "FleetEmployeeNumber": "6965194283",
      "License": "5754979245",
      "JobID": "811783535166",
      "Department": "107656852161",
      "CustomerData": "329102626318",
      "UserID": "906999186917",
      "VehicleID": "77794918",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-023230.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023230.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-023230, TC-023263, TC-023294, TC-023324</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3 · `blocked_verification` 3<br>**Example:** **TC-023206**<br>**Test case IDs:** TC-023206, TC-023242, TC-023272<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-023206** (BR87_TS1_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023242 (BR87_TS2_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023272 (BR87_TS3_TC5) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-023206** (BR87_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023206.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023206.json>))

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
        "CardType": "001"
      },
      "AccountNumber": "245276405532428267240229",
      "CardDiscretionaryBlockData": "839022746263155951361052914161300384587693733063213",
      "EncryptedPINBlockData": "6D6B65A6CE25B5AE090A6C6EC0C2F7BD4659",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "232061",
      "ApprovalNumber": "GZCW4J",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2869186354",
      "JobNumber": "7649174916",
      "DriverIdentificationNumber": "4400130913",
      "FleetEmployeeNumber": "6965194283",
      "License": "5754979245",
      "JobID": "811783535166",
      "Department": "107656852161",
      "CustomerData": "329102626318",
      "UserID": "906999186917",
      "VehicleID": "77794918",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
          "VariableInformation": "28259862"  // ❌ ACTUAL "28259862" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `28259862` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '28259862' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-023206.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023206.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>28259862</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-023206</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>56842766</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-023272</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>93809869</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-023242</td></tr></tbody></table>

</details>

---

## Defect 12: Step message label does not match the transaction actually sent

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8 · `blocked_verification` 8<br>**Example:** **TC-023384**<br>**Test case IDs:** TC-023384..TC-023385, TC-023389..TC-023390, TC-023394..TC-023395, TC-023399..TC-023400<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-023384** (BR87_TS9_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023385 (BR87_TS9_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023389 (BR87_TS10_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023390 (BR87_TS10_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023394 (BR87_TS11_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023395 (BR87_TS11_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023399 (BR87_TS12_TC2) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023400 (BR87_TS12_TC3) - BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-023384** (BR87_TS9_TC2) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-023384.step1.return.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023384.step1.return.json>))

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
        "TransactionType": "7",
        "CardType": "001"
      },
      "AccountNumber": "782793768956608711533531",
      "CardDiscretionaryBlockData": "054841413847206961803505948317360235450801989419297",
      "EncryptedPINBlockData": "E269535EE82BFA9C55575392D27D4B769DD8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "233841",
      "ApprovalNumber": "OC8PDX",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1834595085",
      "JobNumber": "0824516236",
      "DriverIdentificationNumber": "8065044096",
      "FleetEmployeeNumber": "1862556027",
      "License": "4218671301",
      "JobID": "496339919421",
      "Department": "641596567124",
      "CustomerData": "837236299778",
      "UserID": "422175570719",
      "VehicleID": "30147111",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-023384.step2.void-return.json](<../../../Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023384.step2.void-return.json>))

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
        "TransactionType": "U",
        "CardType": "001"
      },
      "AccountNumber": "782793768956608711533531",
      "CardDiscretionaryBlockData": "054841413847206961803505948317360235450801989419297",
      "EncryptedPINBlockData": "19E74BF48744FD4F0C0F337E4ACDBD9AC9A3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "233841",
      "ApprovalNumber": "ELY48W",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2332620665",
      "JobNumber": "9496586304",
      "DriverIdentificationNumber": "2769602657",
      "FleetEmployeeNumber": "6527618760",
      "License": "1826075141",
      "JobID": "293024088429",
      "Department": "995811796887",
      "CustomerData": "018571647769",
      "UserID": "760713174539",
      "VehicleID": "32881704",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/acs_wic_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-023384 (step 2), TC-023385 (step 2), TC-023389 (step 2), TC-023390 (step 2), TC-023394 (step 2), TC-023395 (step 2), TC-023399 (step 2), TC-023400 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 19 candidate(s) not reported: intended violation of a negative test class<br>• 12 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011335Z` · 2026-12-13 01:13 UTC
