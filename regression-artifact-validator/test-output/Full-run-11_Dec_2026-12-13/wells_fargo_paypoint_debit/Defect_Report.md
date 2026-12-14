# Full-run-11_Dec - wells_fargo_paypoint_debit (BR44 BUYPASS ATL105 Wells Fargo PayPoint Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/wells_fargo_paypoint_debit](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit>) - BR `wells_fargo_paypoint_debit` (BR44 BUYPASS ATL105 Wells Fargo PayPoint Debit, build `full-atl105-9605da2653`), validated only from this run's own files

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

Rules on 100%: 306/306 test data files and 183/183 test cases evaluated by 112 rules; AI review: 20/20 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**8 defects** (7 test data · 1 test design · 0 BR / scenario) in 183 test cases and 306 test data files; High 4 · Medium 3 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>91</td><td>94</td></tr>
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>27</td><td>27</td></tr>
<tr><td>4</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>5</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>99</td><td>111</td></tr>
<tr><td>6</td><td><code>D-LIF-008</code> Follow-up POS entry mode does not persist from the original transaction</td><td>Test data defect</td><td>Medium</td><td>10</td><td>11</td></tr>
<tr><td>7</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>8</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>6</td><td>0</td></tr>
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

**183 test cases · 279 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180<br>**Example:** **TC-014115**<br>**Test case IDs:** TC-014115..TC-014117, TC-014119..TC-014123, TC-014125..TC-014126, TC-014133..TC-014151, TC-014154, TC-014156..TC-014162, TC-014164..TC-014168, TC-014170..TC-014171, TC-014178..TC-014193, TC-014195..TC-014196, TC-014198..TC-014201, TC-014203..TC-014207, TC-014209..TC-014210, TC-014217..TC-014233, TC-014235..TC-014236, TC-014238..TC-014255, TC-014257..TC-014298, TC-014300..TC-014317, TC-014319..TC-014329, TC-014331..TC-014332<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-014115** (BR44_TS1_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-014116 (BR44_TS1_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-014117 (BR44_TS1_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-014119 (BR44_TS1_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-014120 (BR44_TS1_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-014121 (BR44_TS1_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-014122 (BR44_TS1_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-014123 (BR44_TS1_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-014125 (BR44_TS1_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-014126 (BR44_TS1_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-014133 (BR44_TS1_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-014134 (BR44_TS1_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-014135 (BR44_TS1_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-014136 (BR44_TS1_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-014137 (BR44_TS1_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-014138 (BR44_TS1_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-014139 (BR44_TS1_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-014140 (BR44_TS1_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014141 (BR44_TS1_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-014142 (BR44_TS1_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014143 (BR44_TS1_TC21) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-014144 (BR44_TS1_TC22) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-014145 (BR44_TS1_TC23) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014146 (BR44_TS1_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-014147 (BR44_TS1_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-014148 (BR44_TS1_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-014149 (BR44_TS1_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014150 (BR44_TS1_TC28) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014151 (BR44_TS1_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014154 (BR44_TS1_TC30) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-014156 (BR44_TS1_TC31) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-014157 (BR44_TS1_TC32) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014158 (BR44_TS1_TC33) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-014159 (BR44_TS1_TC34) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-014160 (BR44_TS2_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014161 (BR44_TS2_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014162 (BR44_TS2_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014164 (BR44_TS2_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014165 (BR44_TS2_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014166 (BR44_TS2_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014167 (BR44_TS2_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014168 (BR44_TS2_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014170 (BR44_TS2_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014171 (BR44_TS2_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014178 (BR44_TS2_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014179 (BR44_TS2_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014180 (BR44_TS2_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014181 (BR44_TS2_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014182 (BR44_TS2_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014183 (BR44_TS2_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014184 (BR44_TS2_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014185 (BR44_TS2_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014186 (BR44_TS2_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014187 (BR44_TS2_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014188 (BR44_TS2_TC21) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014189 (BR44_TS2_TC22) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014190 (BR44_TS2_TC23) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014191 (BR44_TS2_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014192 (BR44_TS2_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014193 (BR44_TS2_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014195 (BR44_TS2_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014196 (BR44_TS2_TC28) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014198 (BR44_TS2_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014199 (BR44_TS3_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014200 (BR44_TS3_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014201 (BR44_TS3_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014203 (BR44_TS3_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014204 (BR44_TS3_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014205 (BR44_TS3_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014206 (BR44_TS3_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014207 (BR44_TS3_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014209 (BR44_TS3_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014210 (BR44_TS3_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014217 (BR44_TS3_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014218 (BR44_TS3_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014219 (BR44_TS3_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014220 (BR44_TS3_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-014221 (BR44_TS3_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014222 (BR44_TS3_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014223 (BR44_TS3_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014224 (BR44_TS3_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014225 (BR44_TS3_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014226 (BR44_TS3_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014227 (BR44_TS3_TC21) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014228 (BR44_TS3_TC22) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014229 (BR44_TS3_TC23) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014230 (BR44_TS3_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014231 (BR44_TS3_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014232 (BR44_TS3_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014233 (BR44_TS3_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014235 (BR44_TS3_TC28) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014236 (BR44_TS3_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014238 (BR44_TS3_TC30) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014239 (BR44_TS4_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-014240 (BR44_TS4_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-014241 (BR44_TS4_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-014242 (BR44_TS4_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-014243 (BR44_TS4_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-014244 (BR44_TS4_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014245 (BR44_TS4_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014246 (BR44_TS4_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014247 (BR44_TS4_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014248 (BR44_TS4_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014249 (BR44_TS4_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-014250 (BR44_TS4_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-014251 (BR44_TS4_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014252 (BR44_TS4_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-014253 (BR44_TS4_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014254 (BR44_TS4_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-014255 (BR44_TS4_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-014257 (BR44_TS5_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014258 (BR44_TS5_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014259 (BR44_TS5_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014260 (BR44_TS5_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014261 (BR44_TS5_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014262 (BR44_TS5_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014263 (BR44_TS5_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014264 (BR44_TS5_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014265 (BR44_TS5_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014266 (BR44_TS5_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014267 (BR44_TS5_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014268 (BR44_TS5_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014269 (BR44_TS5_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014270 (BR44_TS5_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014271 (BR44_TS5_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014272 (BR44_TS5_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014273 (BR44_TS5_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014274 (BR44_TS5_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014275 (BR44_TS6_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014276 (BR44_TS6_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014277 (BR44_TS6_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014278 (BR44_TS6_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014279 (BR44_TS6_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014280 (BR44_TS6_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014281 (BR44_TS6_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014282 (BR44_TS6_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014283 (BR44_TS6_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014284 (BR44_TS6_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014285 (BR44_TS6_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014286 (BR44_TS6_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014287 (BR44_TS6_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014288 (BR44_TS6_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014289 (BR44_TS6_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014290 (BR44_TS6_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014291 (BR44_TS6_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014292 (BR44_TS6_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014293 (BR44_TS7_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-014294 (BR44_TS7_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-014295 (BR44_TS7_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-014296 (BR44_TS7_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014297 (BR44_TS7_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014298 (BR44_TS7_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014300 (BR44_TS8_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014301 (BR44_TS8_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014302 (BR44_TS8_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014303 (BR44_TS8_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014304 (BR44_TS8_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014305 (BR44_TS8_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014306 (BR44_TS8_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014307 (BR44_TS9_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014308 (BR44_TS9_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014309 (BR44_TS9_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014310 (BR44_TS9_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014311 (BR44_TS9_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014312 (BR44_TS9_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014313 (BR44_TS9_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014314 (BR44_TS10_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-014315 (BR44_TS10_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-014316 (BR44_TS10_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-014317 (BR44_TS10_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014319 (BR44_TS11_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-014320 (BR44_TS11_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014321 (BR44_TS11_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014322 (BR44_TS11_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014323 (BR44_TS11_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014324 (BR44_TS12_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-014325 (BR44_TS12_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014326 (BR44_TS12_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014327 (BR44_TS12_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014328 (BR44_TS12_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014329 (BR44_TS6_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm)<br>• TC-014331 (BR44_TS4_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-014332 (BR44_TS4_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-014115** (BR44_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014115.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014115.json>))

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
      "AccountNumber": "040406559121037896405713",
      "CardDiscretionaryBlockData": "761575850292629816250970365372718478725592567799163",
      "EncryptedPINBlockData": "960B404E993F75519A01A7CC0A0CCB3D0D94",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "141151",
      "ApprovalNumber": "1YNKV9",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-014115.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014115.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 279 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>132</code></td><td>150</td><td>1</td><td>TC-014332</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-014329</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>146</code></td><td>164</td><td>1</td><td>TC-014331</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>6</td><td>TC-014144 (step 2), TC-014186 (step 2), TC-014226 (step 2), TC-014250 (step 2), TC-014268 (step 2), TC-014286 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>14</td><td>TC-014314, TC-014315, TC-014316, TC-014317, TC-014319, TC-014320, TC-014321, TC-014322, TC-014323, TC-014324, TC-014325, TC-014326, TC-014327, TC-014328</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>9</td><td>TC-014142 (step 2), TC-014143 (step 2), TC-014184 (step 2), TC-014185 (step 2), TC-014224 (step 2), TC-014225 (step 2), TC-014249 (step 2), TC-014267 (step 2), TC-014285 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>247</td><td>TC-014115, TC-014116, TC-014117, TC-014119, TC-014120, TC-014121, TC-014122, TC-014123, TC-014125, TC-014126, TC-014133, TC-014134, TC-014135, TC-014136, TC-014137, TC-014138, TC-014139, TC-014140, TC-014140 (step 2), TC-014141, TC-014141 (step 2), TC-014142, TC-014143, TC-014144, TC-014145, TC-014145 (step 2), TC-014145 (step 3), TC-014146, TC-014146 (step 2), TC-014146 (step 3), TC-014147, TC-014147 (step 2), TC-014148, TC-014148 (step 2), TC-014148 (step 3), TC-014148 (step 4), TC-014149, TC-014149 (step 2), TC-014150, TC-014150 (step 2), TC-014151, TC-014154, TC-014156, TC-014157, TC-014158, TC-014159, TC-014160, TC-014161, TC-014162, TC-014164, TC-014165, TC-014166, TC-014167, TC-014168, TC-014170, TC-014171, TC-014178, TC-014179, TC-014180, TC-014181, TC-014182, TC-014182 (step 2), TC-014183, TC-014183 (step 2), TC-014184, TC-014185, TC-014186, TC-014187, TC-014187 (step 2), TC-014187 (step 3), TC-014188, TC-014188 (step 2), TC-014188 (step 3), TC-014189, TC-014189 (step 2), TC-014190, TC-014190 (step 2), TC-014190 (step 3), TC-014190 (step 4), TC-014191, TC-014191 (step 2), TC-014192, TC-014192 (step 2), TC-014193, TC-014195, TC-014196, TC-014198, TC-014199, TC-014200, TC-014201, TC-014203, TC-014204, TC-014205, TC-014206, TC-014207, TC-014209, TC-014210, TC-014217, TC-014218, TC-014219, TC-014220, TC-014221, TC-014222, TC-014222 (step 2), TC-014223, TC-014223 (step 2), TC-014224, TC-014225, TC-014226, TC-014227, TC-014227 (step 2), TC-014227 (step 3), TC-014228, TC-014228 (step 2), TC-014228 (step 3), TC-014229, TC-014229 (step 2), TC-014230, TC-014230 (step 2), TC-014230 (step 3), TC-014230 (step 4), TC-014231, TC-014231 (step 2), TC-014232, TC-014232 (step 2), TC-014233, TC-014235, TC-014236, TC-014238, TC-014239, TC-014240, TC-014241, TC-014242, TC-014243, TC-014243 (step 2), TC-014244, TC-014244 (step 2), TC-014245, TC-014245 (step 2), TC-014245 (step 3), TC-014246, TC-014246 (step 2), TC-014246 (step 3), TC-014247, TC-014247 (step 2), TC-014248, TC-014248 (step 2), TC-014249, TC-014250, TC-014251, TC-014251 (step 2), TC-014251 (step 3), TC-014252, TC-014252 (step 2), TC-014253, TC-014253 (step 2), TC-014254, TC-014255, TC-014255 (step 2), TC-014257, TC-014258, TC-014259, TC-014260, TC-014261, TC-014261 (step 2), TC-014262, TC-014262 (step 2), TC-014263, TC-014263 (step 2), TC-014263 (step 3), TC-014264, TC-014264 (step 2), TC-014264 (step 3), TC-014265, TC-014265 (step 2), TC-014266, TC-014266 (step 2), TC-014267, TC-014268, TC-014269, TC-014269 (step 2), TC-014269 (step 3), TC-014270, TC-014270 (step 2), TC-014271, TC-014271 (step 2), TC-014272, TC-014273, TC-014273 (step 2), TC-014274, TC-014275, TC-014276, TC-014277, TC-014278, TC-014279, TC-014279 (step 2), TC-014280, TC-014280 (step 2), TC-014281, TC-014281 (step 2), TC-014281 (step 3), TC-014282, TC-014282 (step 2), TC-014282 (step 3), TC-014283, TC-014283 (step 2), TC-014284, TC-014284 (step 2), TC-014285, TC-014286, TC-014287, TC-014287 (step 2), TC-014287 (step 3), TC-014288, TC-014288 (step 2), TC-014289, TC-014289 (step 2), TC-014290, TC-014291, TC-014291 (step 2), TC-014292, TC-014293, TC-014294, TC-014295, TC-014296, TC-014296 (step 2), TC-014297, TC-014297 (step 2), TC-014298, TC-014300, TC-014301, TC-014302, TC-014303, TC-014303 (step 2), TC-014304, TC-014304 (step 2), TC-014305, TC-014306, TC-014307, TC-014308, TC-014309, TC-014310, TC-014310 (step 2), TC-014311, TC-014311 (step 2), TC-014312, TC-014313</td></tr></tbody></table>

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

**91 test cases · 94 test data files** (85 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 91 · `needs_client_input` 60 · `requires_review` 91<br>**Example:** **TC-014115**<br>**Test case IDs:** TC-014115..TC-014117, TC-014119..TC-014123, TC-014125..TC-014126, TC-014133..TC-014151, TC-014154, TC-014156..TC-014157, TC-014160..TC-014162, TC-014164..TC-014168, TC-014170..TC-014171, TC-014178..TC-014193, TC-014195..TC-014196, TC-014198..TC-014201, TC-014203..TC-014207, TC-014209..TC-014210, TC-014217..TC-014233, TC-014235..TC-014236, TC-014238<br>

<details><summary>All 91 test cases (ID - name)</summary>

• **TC-014115** (BR44_TS1_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-014116 (BR44_TS1_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-014117 (BR44_TS1_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-014119 (BR44_TS1_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-014120 (BR44_TS1_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-014121 (BR44_TS1_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-014122 (BR44_TS1_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-014123 (BR44_TS1_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-014125 (BR44_TS1_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-014126 (BR44_TS1_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-014133 (BR44_TS1_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-014134 (BR44_TS1_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-014135 (BR44_TS1_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-014136 (BR44_TS1_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-014137 (BR44_TS1_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-014138 (BR44_TS1_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-014139 (BR44_TS1_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-014140 (BR44_TS1_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014141 (BR44_TS1_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-014142 (BR44_TS1_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014143 (BR44_TS1_TC21) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-014144 (BR44_TS1_TC22) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-014145 (BR44_TS1_TC23) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014146 (BR44_TS1_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-014147 (BR44_TS1_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-014148 (BR44_TS1_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-014149 (BR44_TS1_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014150 (BR44_TS1_TC28) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014151 (BR44_TS1_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014154 (BR44_TS1_TC30) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-014156 (BR44_TS1_TC31) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-014157 (BR44_TS1_TC32) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014160 (BR44_TS2_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014161 (BR44_TS2_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014162 (BR44_TS2_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014164 (BR44_TS2_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014165 (BR44_TS2_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014166 (BR44_TS2_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014167 (BR44_TS2_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014168 (BR44_TS2_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014170 (BR44_TS2_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014171 (BR44_TS2_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014178 (BR44_TS2_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014179 (BR44_TS2_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014180 (BR44_TS2_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014181 (BR44_TS2_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014182 (BR44_TS2_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014183 (BR44_TS2_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014184 (BR44_TS2_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014185 (BR44_TS2_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014186 (BR44_TS2_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014187 (BR44_TS2_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014188 (BR44_TS2_TC21) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014189 (BR44_TS2_TC22) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014190 (BR44_TS2_TC23) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014191 (BR44_TS2_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014192 (BR44_TS2_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014193 (BR44_TS2_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014195 (BR44_TS2_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014196 (BR44_TS2_TC28) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014198 (BR44_TS2_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014199 (BR44_TS3_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014200 (BR44_TS3_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014201 (BR44_TS3_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014203 (BR44_TS3_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014204 (BR44_TS3_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014205 (BR44_TS3_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014206 (BR44_TS3_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014207 (BR44_TS3_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014209 (BR44_TS3_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014210 (BR44_TS3_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014217 (BR44_TS3_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014218 (BR44_TS3_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014219 (BR44_TS3_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014220 (BR44_TS3_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-014221 (BR44_TS3_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014222 (BR44_TS3_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014223 (BR44_TS3_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014224 (BR44_TS3_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014225 (BR44_TS3_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014226 (BR44_TS3_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014227 (BR44_TS3_TC21) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014228 (BR44_TS3_TC22) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014229 (BR44_TS3_TC23) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014230 (BR44_TS3_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014231 (BR44_TS3_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014232 (BR44_TS3_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014233 (BR44_TS3_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014235 (BR44_TS3_TC28) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014236 (BR44_TS3_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014238 (BR44_TS3_TC30) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-014115** (BR44_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014115.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014115.json>))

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
      "AccountNumber": "040406559121037896405713",
      "CardDiscretionaryBlockData": "761575850292629816250970365372718478725592567799163",
      "EncryptedPINBlockData": "960B404E993F75519A01A7CC0A0CCB3D0D94",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "141151",
      "ApprovalNumber": "1YNKV9",  // ❌ ACTUAL "1YNKV9" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `1YNKV9` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-014115.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014115.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 94 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>00PQ82</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014228</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0BCQLK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014144</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>15Q4BG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014143</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1B5Y3X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014182</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1BA1JN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014232</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1IRBJ5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014193</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1XA292</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014141</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1YNKV9</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-014115, TC-014116, TC-014117, TC-014119, TC-014120, TC-014121, TC-014122, TC-014123, TC-014125, TC-014126, TC-014133, TC-014134, TC-014135, TC-014136, TC-014137, TC-014138, TC-014139, TC-014154, TC-014156, TC-014157</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>38U504</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014146 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4EFDBK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014149</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>565NP8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014151</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>69LM0P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014185</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>70MJI0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014227</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ASXPK7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014147</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AYRXR3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014186</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B1FHCL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014146</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BF63QY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014192</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BZCYUW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014187</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C4YSF2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014222</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C7DISE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014191</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CLK0G4</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-014160, TC-014161, TC-014162, TC-014164, TC-014165, TC-014166, TC-014167, TC-014168, TC-014170, TC-014171, TC-014178, TC-014179, TC-014180, TC-014181, TC-014195, TC-014196, TC-014198</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D19EX5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014230</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D1LSXT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014189</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DM0WTS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014142</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EM3SUD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014188 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GV783W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014224</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GX47IU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014229</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HMJYY7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014183</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JSGSY3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014150</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L5BRT5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014228 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LWO8WP</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-014199, TC-014200, TC-014201, TC-014203, TC-014204, TC-014205, TC-014206, TC-014207, TC-014209, TC-014210, TC-014217, TC-014218, TC-014219, TC-014220, TC-014221, TC-014235, TC-014236, TC-014238</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O2BO7C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014148</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OPCI1H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014231</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q93HZP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014225</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QNECPR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014140</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R8BN1D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014226</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RAHTHJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014188</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RM9QAH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014190</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ROOWQ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014145</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VUS8SA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014233</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YR9DW9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014223</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZLQP9C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014184</td></tr></tbody></table>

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

**27 test cases · 27 test data files** (27 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 17 · `requires_review` 27<br>**Example:** **TC-014149**<br>**Test case IDs:** TC-014149..TC-014151, TC-014191..TC-014193, TC-014231..TC-014233, TC-014252..TC-014254, TC-014270..TC-014272, TC-014288..TC-014290, TC-014297..TC-014298, TC-014304..TC-014305, TC-014311..TC-014312, TC-014317, TC-014322, TC-014327<br>

<details><summary>All 27 test cases (ID - name)</summary>

• **TC-014149** (BR44_TS1_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014150 (BR44_TS1_TC28) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014151 (BR44_TS1_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014191 (BR44_TS2_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014192 (BR44_TS2_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014193 (BR44_TS2_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014231 (BR44_TS3_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014232 (BR44_TS3_TC26) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014233 (BR44_TS3_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014252 (BR44_TS4_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-014253 (BR44_TS4_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014254 (BR44_TS4_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-014270 (BR44_TS5_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014271 (BR44_TS5_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014272 (BR44_TS5_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014288 (BR44_TS6_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014289 (BR44_TS6_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014290 (BR44_TS6_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014297 (BR44_TS7_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014298 (BR44_TS7_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014304 (BR44_TS8_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014305 (BR44_TS8_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014311 (BR44_TS9_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014312 (BR44_TS9_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014317 (BR44_TS10_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014322 (BR44_TS11_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014327 (BR44_TS12_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-014149** (BR44_TS1_TC27) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014149.step1.purchase.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014149.step1.purchase.json>))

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
      "AccountNumber": "824131486803447478035373",
      "CardDiscretionaryBlockData": "426951400494385800343200877540798889515365793477787",
      "EncryptedPINBlockData": "1222F4A993DEDBCBEEDD8A8C7D29C5D49E63",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "141491",
      "ApprovalNumber": "4EFDBK",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-014149.step2.reversal.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014149.step2.reversal.json>))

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
      "AccountNumber": "824131486803447478035373",
      "CardDiscretionaryBlockData": "426951400494385800343200877540798889515365793477787",
      "EncryptedPINBlockData": "8164F359502AEF47B3DA3FD297BC354959FA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "141491",
      "ApprovalNumber": "48OPA9",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-014149.step3.totals.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014149.step3.totals.json>))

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
      "HardwareVersion": "WY0PDIMI",
      "SoftwareVersion": "NAJBIGHN",
      "FirmwareVersion": "L45IWGFG",
      "SequenceNumber": "141492",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-014149.step3.totals.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014149.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 27 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>27</td><td>TC-014149 (step 3), TC-014150 (step 3), TC-014151 (step 2), TC-014191 (step 3), TC-014192 (step 3), TC-014193 (step 2), TC-014231 (step 3), TC-014232 (step 3), TC-014233 (step 2), TC-014252 (step 3), TC-014253 (step 3), TC-014254 (step 2), TC-014270 (step 3), TC-014271 (step 3), TC-014272 (step 2), TC-014288 (step 3), TC-014289 (step 3), TC-014290 (step 2), TC-014297 (step 3), TC-014298 (step 2), TC-014304 (step 3), TC-014305 (step 2), TC-014311 (step 3), TC-014312 (step 2), TC-014317 (step 2), TC-014322 (step 2), TC-014327 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-014156**<br>**Test case IDs:** TC-014156, TC-014198, TC-014238<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014156** (BR44_TS1_TC31) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-014198 (BR44_TS2_TC29) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014238 (BR44_TS3_TC30) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-014156** (BR44_TS1_TC31) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014156.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014156.json>))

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
      "AccountNumber": "040406559121037896405713",
      "CardDiscretionaryBlockData": "761575850292629816250970365372718478725592567799163",
      "EncryptedPINBlockData": "960B404E993F75519A01A7CC0A0CCB3D0D94",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "141561",
      "ApprovalNumber": "1YNKV9",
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
          "VariableInformation": "9592"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-014156.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014156.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>3</td><td>TC-014156, TC-014198, TC-014238</td></tr></tbody></table>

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

**99 test cases · 111 test data files** (87 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 99 · `needs_client_input` 72 · `requires_review` 99<br>**Example:** **TC-014239**<br>**Test case IDs:** TC-014140, TC-014142, TC-014149, TC-014157..TC-014159, TC-014182, TC-014184, TC-014191, TC-014222, TC-014224, TC-014231, TC-014239..TC-014255, TC-014257..TC-014298, TC-014300..TC-014317, TC-014319..TC-014328<br>

<details><summary>All 99 test cases (ID - name)</summary>

• TC-014140 (BR44_TS1_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014142 (BR44_TS1_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014149 (BR44_TS1_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014157 (BR44_TS1_TC32) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014158 (BR44_TS1_TC33) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-014159 (BR44_TS1_TC34) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-014182 (BR44_TS2_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014184 (BR44_TS2_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014191 (BR44_TS2_TC24) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014222 (BR44_TS3_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014224 (BR44_TS3_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014231 (BR44_TS3_TC25) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-014239** (BR44_TS4_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-014240 (BR44_TS4_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-014241 (BR44_TS4_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-014242 (BR44_TS4_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-014243 (BR44_TS4_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-014244 (BR44_TS4_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014245 (BR44_TS4_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014246 (BR44_TS4_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014247 (BR44_TS4_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014248 (BR44_TS4_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014249 (BR44_TS4_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-014250 (BR44_TS4_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-014251 (BR44_TS4_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014252 (BR44_TS4_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-014253 (BR44_TS4_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014254 (BR44_TS4_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-014255 (BR44_TS4_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-014257 (BR44_TS5_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014258 (BR44_TS5_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014259 (BR44_TS5_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014260 (BR44_TS5_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014261 (BR44_TS5_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014262 (BR44_TS5_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014263 (BR44_TS5_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014264 (BR44_TS5_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014265 (BR44_TS5_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014266 (BR44_TS5_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014267 (BR44_TS5_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014268 (BR44_TS5_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014269 (BR44_TS5_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014270 (BR44_TS5_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014271 (BR44_TS5_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014272 (BR44_TS5_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014273 (BR44_TS5_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014274 (BR44_TS5_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014275 (BR44_TS6_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014276 (BR44_TS6_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014277 (BR44_TS6_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014278 (BR44_TS6_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014279 (BR44_TS6_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014280 (BR44_TS6_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014281 (BR44_TS6_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014282 (BR44_TS6_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014283 (BR44_TS6_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014284 (BR44_TS6_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014285 (BR44_TS6_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014286 (BR44_TS6_TC13) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014287 (BR44_TS6_TC14) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014288 (BR44_TS6_TC15) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014289 (BR44_TS6_TC16) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014290 (BR44_TS6_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014291 (BR44_TS6_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014292 (BR44_TS6_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014293 (BR44_TS7_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-014294 (BR44_TS7_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-014295 (BR44_TS7_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-014296 (BR44_TS7_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014297 (BR44_TS7_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014298 (BR44_TS7_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014300 (BR44_TS8_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014301 (BR44_TS8_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014302 (BR44_TS8_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014303 (BR44_TS8_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014304 (BR44_TS8_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014305 (BR44_TS8_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014306 (BR44_TS8_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014307 (BR44_TS9_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014308 (BR44_TS9_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014309 (BR44_TS9_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014310 (BR44_TS9_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014311 (BR44_TS9_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014312 (BR44_TS9_TC6) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014313 (BR44_TS9_TC7) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014314 (BR44_TS10_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-014315 (BR44_TS10_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-014316 (BR44_TS10_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-014317 (BR44_TS10_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014319 (BR44_TS11_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-014320 (BR44_TS11_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014321 (BR44_TS11_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014322 (BR44_TS11_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014323 (BR44_TS11_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014324 (BR44_TS12_TC1) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-014325 (BR44_TS12_TC2) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014326 (BR44_TS12_TC3) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014327 (BR44_TS12_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014328 (BR44_TS12_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-014239** (BR44_TS4_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-014239.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014239.json>))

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
      "AccountNumber": "665560072098358888392739",
      "CardDiscretionaryBlockData": "256902121512630751171157900509263849822354562475747",
      "EncryptedPINBlockData": "7D29F17B22666F7B59E66EB82E43D218E781",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "142391",
      "ApprovalNumber": "ET7851",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-014239.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014239.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 111 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>111</td><td>TC-014140 (step 2), TC-014142 (step 2), TC-014149 (step 2), TC-014157, TC-014158, TC-014159, TC-014182 (step 2), TC-014184 (step 2), TC-014191 (step 2), TC-014222 (step 2), TC-014224 (step 2), TC-014231 (step 2), TC-014239, TC-014240, TC-014241, TC-014242, TC-014243, TC-014244, TC-014245, TC-014245 (step 3), TC-014246, TC-014247, TC-014248, TC-014249, TC-014250, TC-014250 (step 2), TC-014251, TC-014252, TC-014253, TC-014254, TC-014255, TC-014257, TC-014258, TC-014259, TC-014260, TC-014261, TC-014262, TC-014263, TC-014263 (step 3), TC-014264, TC-014265, TC-014266, TC-014267, TC-014268, TC-014268 (step 2), TC-014269, TC-014270, TC-014271, TC-014272, TC-014273, TC-014274, TC-014275, TC-014276, TC-014277, TC-014278, TC-014279, TC-014280, TC-014281, TC-014281 (step 3), TC-014282, TC-014283, TC-014284, TC-014285, TC-014286, TC-014286 (step 2), TC-014287, TC-014288, TC-014289, TC-014290, TC-014291, TC-014292, TC-014293, TC-014294, TC-014295, TC-014296, TC-014296 (step 2), TC-014297, TC-014297 (step 2), TC-014298, TC-014300, TC-014301, TC-014302, TC-014303, TC-014303 (step 2), TC-014304, TC-014304 (step 2), TC-014305, TC-014306, TC-014307, TC-014308, TC-014309, TC-014310, TC-014310 (step 2), TC-014311, TC-014311 (step 2), TC-014312, TC-014313, TC-014314, TC-014315, TC-014316, TC-014317, TC-014319, TC-014320, TC-014321, TC-014322, TC-014323, TC-014324, TC-014325, TC-014326, TC-014327, TC-014328</td></tr></tbody></table>

</details>

---

## Defect 6: Follow-up POS entry mode does not persist from the original transaction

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-014244**<br>**Test case IDs:** TC-014140, TC-014142, TC-014149, TC-014244..TC-014248, TC-014253, TC-014255<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-014140 (BR44_TS1_TC18) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014142 (BR44_TS1_TC20) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014149 (BR44_TS1_TC27) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-014244** (BR44_TS4_TC8) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014245 (BR44_TS4_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014246 (BR44_TS4_TC10) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014247 (BR44_TS4_TC11) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014248 (BR44_TS4_TC12) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014253 (BR44_TS4_TC17) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014255 (BR44_TS4_TC19) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-014244** (BR44_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-014244.step1.auth-only.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014244.step1.auth-only.json>))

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
      "AccountNumber": "591523449438974564613038",
      "CardDiscretionaryBlockData": "291314723647972012741425465051150103273043808817219",
      "EncryptedPINBlockData": "DEE32175FE9EE89E84D5EFC021F7D6ABE1BF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "142441",
      "ApprovalNumber": "91VL3E",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-014244.step2.completion.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014244.step2.completion.json>))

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
      "AccountNumber": "591523449438974564613038",
      "CardDiscretionaryBlockData": "291314723647972012741425465051150103273043808817219",
      "EncryptedPINBlockData": "5754D5B9E4E5719948106EF9E0E0B040DB56",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "142441",
      "ApprovalNumber": "8VBUVO",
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-014244.step2.completion.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014244.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-014140 (step 2), TC-014142 (step 2), TC-014149 (step 2), TC-014244 (step 2), TC-014245 (step 2), TC-014245 (step 3), TC-014246 (step 2), TC-014247 (step 2), TC-014248 (step 2), TC-014253 (step 2), TC-014255 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-014125**<br>**Test case IDs:** TC-014125, TC-014170, TC-014209<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014125** (BR44_TS1_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-014170 (BR44_TS2_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014209 (BR44_TS3_TC9) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-014125** (BR44_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014125.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014125.json>))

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
      "AccountNumber": "040406559121037896405713",
      "CardDiscretionaryBlockData": "761575850292629816250970365372718478725592567799163",
      "EncryptedPINBlockData": "960B404E993F75519A01A7CC0A0CCB3D0D94",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "141251",
      "ApprovalNumber": "1YNKV9",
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
          "VariableInformation": "77718892"  // ❌ ACTUAL "77718892" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `77718892` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '77718892' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-014125.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014125.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>66030453</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-014170</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>74239857</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-014209</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>77718892</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-014125</td></tr></tbody></table>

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 4 · `requires_review` 6<br>**Example:** **TC-014296**<br>**Test case IDs:** TC-014296..TC-014297, TC-014303..TC-014304, TC-014310..TC-014311<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-014296** (BR44_TS7_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014297 (BR44_TS7_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014303 (BR44_TS8_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014304 (BR44_TS8_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014310 (BR44_TS9_TC4) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014311 (BR44_TS9_TC5) - BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-014296** (BR44_TS7_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wells Fargo PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-014296.step1.return.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014296.step1.return.json>))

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
      "AccountNumber": "463631657768376103089071",
      "CardDiscretionaryBlockData": "647851049543195478804990844686612171006462988625766",
      "EncryptedPINBlockData": "BDF5C09EAD010DAC77065FEC1B0B3B234601",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "142961",
      "ApprovalNumber": "6M4MK0",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-014296.step2.void-return.json](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_data/TD-TC-014296.step2.void-return.json>))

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
      "AccountNumber": "463631657768376103089071",
      "CardDiscretionaryBlockData": "647851049543195478804990844686612171006462988625766",
      "EncryptedPINBlockData": "9B5379B42F0964C0056E764E8EA1E3859DA0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "142961",
      "ApprovalNumber": "NQ8XZ3",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wells_fargo_paypoint_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>6</td><td>TC-014296 (step 2), TC-014297 (step 2), TC-014303 (step 2), TC-014304 (step 2), TC-014310 (step 2), TC-014311 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233214Z` · 2026-12-12 23:35 UTC
