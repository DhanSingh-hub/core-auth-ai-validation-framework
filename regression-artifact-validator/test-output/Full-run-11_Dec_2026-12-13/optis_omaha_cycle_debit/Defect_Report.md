# Full-run-11_Dec - optis_omaha_cycle_debit (BR90 BUYPASS ATL105 Optis (Omaha) Cycle Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/optis_omaha_cycle_debit](<../../../Full-run-11_Dec/optis_omaha_cycle_debit>) - BR `optis_omaha_cycle_debit` (BR90 BUYPASS ATL105 Optis (Omaha) Cycle Debit, build `full-atl105-d4a05d5174`), validated only from this run's own files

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

**183 test cases · 279 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180<br>**Example:** **TC-024163**<br>**Test case IDs:** TC-024163..TC-024165, TC-024167..TC-024171, TC-024173..TC-024174, TC-024181..TC-024199, TC-024202, TC-024204..TC-024210, TC-024212..TC-024216, TC-024218..TC-024219, TC-024226..TC-024241, TC-024243..TC-024244, TC-024246..TC-024249, TC-024251..TC-024255, TC-024257..TC-024258, TC-024265..TC-024281, TC-024283..TC-024284, TC-024286..TC-024303, TC-024305..TC-024346, TC-024348..TC-024365, TC-024367..TC-024377, TC-024379..TC-024380<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-024163** (BR90_TS1_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-024164 (BR90_TS1_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-024165 (BR90_TS1_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-024167 (BR90_TS1_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-024168 (BR90_TS1_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-024169 (BR90_TS1_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-024170 (BR90_TS1_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-024171 (BR90_TS1_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-024173 (BR90_TS1_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-024174 (BR90_TS1_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-024181 (BR90_TS1_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-024182 (BR90_TS1_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-024183 (BR90_TS1_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-024184 (BR90_TS1_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-024185 (BR90_TS1_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-024186 (BR90_TS1_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-024187 (BR90_TS1_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-024188 (BR90_TS1_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-024189 (BR90_TS1_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-024190 (BR90_TS1_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-024191 (BR90_TS1_TC21) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-024192 (BR90_TS1_TC22) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-024193 (BR90_TS1_TC23) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-024194 (BR90_TS1_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-024195 (BR90_TS1_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-024196 (BR90_TS1_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-024197 (BR90_TS1_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-024198 (BR90_TS1_TC28) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-024199 (BR90_TS1_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-024202 (BR90_TS1_TC30) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-024204 (BR90_TS1_TC31) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-024205 (BR90_TS1_TC32) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-024206 (BR90_TS1_TC33) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-024207 (BR90_TS1_TC34) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-024208 (BR90_TS2_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-024209 (BR90_TS2_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024210 (BR90_TS2_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024212 (BR90_TS2_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-024213 (BR90_TS2_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-024214 (BR90_TS2_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-024215 (BR90_TS2_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-024216 (BR90_TS2_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-024218 (BR90_TS2_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-024219 (BR90_TS2_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-024226 (BR90_TS2_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-024227 (BR90_TS2_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-024228 (BR90_TS2_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-024229 (BR90_TS2_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-024230 (BR90_TS2_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-024231 (BR90_TS2_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-024232 (BR90_TS2_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-024233 (BR90_TS2_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-024234 (BR90_TS2_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024235 (BR90_TS2_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024236 (BR90_TS2_TC21) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-024237 (BR90_TS2_TC22) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-024238 (BR90_TS2_TC23) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-024239 (BR90_TS2_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024240 (BR90_TS2_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024241 (BR90_TS2_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024243 (BR90_TS2_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024244 (BR90_TS2_TC28) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-024246 (BR90_TS2_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-024247 (BR90_TS3_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-024248 (BR90_TS3_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024249 (BR90_TS3_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024251 (BR90_TS3_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-024252 (BR90_TS3_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-024253 (BR90_TS3_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-024254 (BR90_TS3_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-024255 (BR90_TS3_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-024257 (BR90_TS3_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-024258 (BR90_TS3_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-024265 (BR90_TS3_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-024266 (BR90_TS3_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-024267 (BR90_TS3_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-024268 (BR90_TS3_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-024269 (BR90_TS3_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-024270 (BR90_TS3_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-024271 (BR90_TS3_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-024272 (BR90_TS3_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-024273 (BR90_TS3_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-024274 (BR90_TS3_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024275 (BR90_TS3_TC21) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024276 (BR90_TS3_TC22) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-024277 (BR90_TS3_TC23) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-024278 (BR90_TS3_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-024279 (BR90_TS3_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024280 (BR90_TS3_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024281 (BR90_TS3_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024283 (BR90_TS3_TC28) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024284 (BR90_TS3_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-024286 (BR90_TS3_TC30) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-024287 (BR90_TS4_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-024288 (BR90_TS4_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-024289 (BR90_TS4_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-024290 (BR90_TS4_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-024291 (BR90_TS4_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-024292 (BR90_TS4_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-024293 (BR90_TS4_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-024294 (BR90_TS4_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-024295 (BR90_TS4_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-024296 (BR90_TS4_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-024297 (BR90_TS4_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-024298 (BR90_TS4_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-024299 (BR90_TS4_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-024300 (BR90_TS4_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-024301 (BR90_TS4_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-024302 (BR90_TS4_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-024303 (BR90_TS4_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-024305 (BR90_TS5_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-024306 (BR90_TS5_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024307 (BR90_TS5_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024308 (BR90_TS5_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-024309 (BR90_TS5_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-024310 (BR90_TS5_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-024311 (BR90_TS5_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024312 (BR90_TS5_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024313 (BR90_TS5_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-024314 (BR90_TS5_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-024315 (BR90_TS5_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-024316 (BR90_TS5_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024317 (BR90_TS5_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024318 (BR90_TS5_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024319 (BR90_TS5_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024320 (BR90_TS5_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024321 (BR90_TS5_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-024322 (BR90_TS5_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024323 (BR90_TS6_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-024324 (BR90_TS6_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024325 (BR90_TS6_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024326 (BR90_TS6_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-024327 (BR90_TS6_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-024328 (BR90_TS6_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-024329 (BR90_TS6_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024330 (BR90_TS6_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024331 (BR90_TS6_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-024332 (BR90_TS6_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-024333 (BR90_TS6_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-024334 (BR90_TS6_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024335 (BR90_TS6_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024336 (BR90_TS6_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024337 (BR90_TS6_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024338 (BR90_TS6_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024339 (BR90_TS6_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-024340 (BR90_TS6_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024341 (BR90_TS7_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-024342 (BR90_TS7_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-024343 (BR90_TS7_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-024344 (BR90_TS7_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-024345 (BR90_TS7_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-024346 (BR90_TS7_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-024348 (BR90_TS8_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-024349 (BR90_TS8_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024350 (BR90_TS8_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024351 (BR90_TS8_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-024352 (BR90_TS8_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024353 (BR90_TS8_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024354 (BR90_TS8_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024355 (BR90_TS9_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-024356 (BR90_TS9_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024357 (BR90_TS9_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024358 (BR90_TS9_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-024359 (BR90_TS9_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024360 (BR90_TS9_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024361 (BR90_TS9_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024362 (BR90_TS10_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-024363 (BR90_TS10_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-024364 (BR90_TS10_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-024365 (BR90_TS10_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-024367 (BR90_TS11_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-024368 (BR90_TS11_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-024369 (BR90_TS11_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-024370 (BR90_TS11_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024371 (BR90_TS11_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-024372 (BR90_TS12_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-024373 (BR90_TS12_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-024374 (BR90_TS12_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-024375 (BR90_TS12_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024376 (BR90_TS12_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-024377 (BR90_TS6_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm)<br>• TC-024379 (BR90_TS4_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-024380 (BR90_TS4_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-024163** (BR90_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-024163.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024163.json>))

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
      "AccountNumber": "580665958378168564057039",
      "CardDiscretionaryBlockData": "831226859001298376459582612448873687532271319282441",
      "EncryptedPINBlockData": "BAB44E451E5DB637037CFA6D8B122CB8074E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "241631",
      "ApprovalNumber": "1WIVHI",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-024163.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024163.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 279 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>132</code></td><td>150</td><td>1</td><td>TC-024380</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-024377</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>146</code></td><td>164</td><td>1</td><td>TC-024379</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>6</td><td>TC-024192 (step 2), TC-024234 (step 2), TC-024274 (step 2), TC-024298 (step 2), TC-024316 (step 2), TC-024334 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>14</td><td>TC-024362, TC-024363, TC-024364, TC-024365, TC-024367, TC-024368, TC-024369, TC-024370, TC-024371, TC-024372, TC-024373, TC-024374, TC-024375, TC-024376</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>9</td><td>TC-024190 (step 2), TC-024191 (step 2), TC-024232 (step 2), TC-024233 (step 2), TC-024272 (step 2), TC-024273 (step 2), TC-024297 (step 2), TC-024315 (step 2), TC-024333 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>247</td><td>TC-024163, TC-024164, TC-024165, TC-024167, TC-024168, TC-024169, TC-024170, TC-024171, TC-024173, TC-024174, TC-024181, TC-024182, TC-024183, TC-024184, TC-024185, TC-024186, TC-024187, TC-024188, TC-024188 (step 2), TC-024189, TC-024189 (step 2), TC-024190, TC-024191, TC-024192, TC-024193, TC-024193 (step 2), TC-024193 (step 3), TC-024194, TC-024194 (step 2), TC-024194 (step 3), TC-024195, TC-024195 (step 2), TC-024196, TC-024196 (step 2), TC-024196 (step 3), TC-024196 (step 4), TC-024197, TC-024197 (step 2), TC-024198, TC-024198 (step 2), TC-024199, TC-024202, TC-024204, TC-024205, TC-024206, TC-024207, TC-024208, TC-024209, TC-024210, TC-024212, TC-024213, TC-024214, TC-024215, TC-024216, TC-024218, TC-024219, TC-024226, TC-024227, TC-024228, TC-024229, TC-024230, TC-024230 (step 2), TC-024231, TC-024231 (step 2), TC-024232, TC-024233, TC-024234, TC-024235, TC-024235 (step 2), TC-024235 (step 3), TC-024236, TC-024236 (step 2), TC-024236 (step 3), TC-024237, TC-024237 (step 2), TC-024238, TC-024238 (step 2), TC-024238 (step 3), TC-024238 (step 4), TC-024239, TC-024239 (step 2), TC-024240, TC-024240 (step 2), TC-024241, TC-024243, TC-024244, TC-024246, TC-024247, TC-024248, TC-024249, TC-024251, TC-024252, TC-024253, TC-024254, TC-024255, TC-024257, TC-024258, TC-024265, TC-024266, TC-024267, TC-024268, TC-024269, TC-024270, TC-024270 (step 2), TC-024271, TC-024271 (step 2), TC-024272, TC-024273, TC-024274, TC-024275, TC-024275 (step 2), TC-024275 (step 3), TC-024276, TC-024276 (step 2), TC-024276 (step 3), TC-024277, TC-024277 (step 2), TC-024278, TC-024278 (step 2), TC-024278 (step 3), TC-024278 (step 4), TC-024279, TC-024279 (step 2), TC-024280, TC-024280 (step 2), TC-024281, TC-024283, TC-024284, TC-024286, TC-024287, TC-024288, TC-024289, TC-024290, TC-024291, TC-024291 (step 2), TC-024292, TC-024292 (step 2), TC-024293, TC-024293 (step 2), TC-024293 (step 3), TC-024294, TC-024294 (step 2), TC-024294 (step 3), TC-024295, TC-024295 (step 2), TC-024296, TC-024296 (step 2), TC-024297, TC-024298, TC-024299, TC-024299 (step 2), TC-024299 (step 3), TC-024300, TC-024300 (step 2), TC-024301, TC-024301 (step 2), TC-024302, TC-024303, TC-024303 (step 2), TC-024305, TC-024306, TC-024307, TC-024308, TC-024309, TC-024309 (step 2), TC-024310, TC-024310 (step 2), TC-024311, TC-024311 (step 2), TC-024311 (step 3), TC-024312, TC-024312 (step 2), TC-024312 (step 3), TC-024313, TC-024313 (step 2), TC-024314, TC-024314 (step 2), TC-024315, TC-024316, TC-024317, TC-024317 (step 2), TC-024317 (step 3), TC-024318, TC-024318 (step 2), TC-024319, TC-024319 (step 2), TC-024320, TC-024321, TC-024321 (step 2), TC-024322, TC-024323, TC-024324, TC-024325, TC-024326, TC-024327, TC-024327 (step 2), TC-024328, TC-024328 (step 2), TC-024329, TC-024329 (step 2), TC-024329 (step 3), TC-024330, TC-024330 (step 2), TC-024330 (step 3), TC-024331, TC-024331 (step 2), TC-024332, TC-024332 (step 2), TC-024333, TC-024334, TC-024335, TC-024335 (step 2), TC-024335 (step 3), TC-024336, TC-024336 (step 2), TC-024337, TC-024337 (step 2), TC-024338, TC-024339, TC-024339 (step 2), TC-024340, TC-024341, TC-024342, TC-024343, TC-024344, TC-024344 (step 2), TC-024345, TC-024345 (step 2), TC-024346, TC-024348, TC-024349, TC-024350, TC-024351, TC-024351 (step 2), TC-024352, TC-024352 (step 2), TC-024353, TC-024354, TC-024355, TC-024356, TC-024357, TC-024358, TC-024358 (step 2), TC-024359, TC-024359 (step 2), TC-024360, TC-024361</td></tr></tbody></table>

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

**91 test cases · 94 test data files** (85 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 91 · `needs_client_input` 60 · `requires_review` 91<br>**Example:** **TC-024163**<br>**Test case IDs:** TC-024163..TC-024165, TC-024167..TC-024171, TC-024173..TC-024174, TC-024181..TC-024199, TC-024202, TC-024204..TC-024205, TC-024208..TC-024210, TC-024212..TC-024216, TC-024218..TC-024219, TC-024226..TC-024241, TC-024243..TC-024244, TC-024246..TC-024249, TC-024251..TC-024255, TC-024257..TC-024258, TC-024265..TC-024281, TC-024283..TC-024284, TC-024286<br>

<details><summary>All 91 test cases (ID - name)</summary>

• **TC-024163** (BR90_TS1_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-024164 (BR90_TS1_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-024165 (BR90_TS1_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-024167 (BR90_TS1_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-024168 (BR90_TS1_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-024169 (BR90_TS1_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-024170 (BR90_TS1_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-024171 (BR90_TS1_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-024173 (BR90_TS1_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-024174 (BR90_TS1_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-024181 (BR90_TS1_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-024182 (BR90_TS1_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-024183 (BR90_TS1_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-024184 (BR90_TS1_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-024185 (BR90_TS1_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-024186 (BR90_TS1_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-024187 (BR90_TS1_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-024188 (BR90_TS1_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-024189 (BR90_TS1_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-024190 (BR90_TS1_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-024191 (BR90_TS1_TC21) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-024192 (BR90_TS1_TC22) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-024193 (BR90_TS1_TC23) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-024194 (BR90_TS1_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-024195 (BR90_TS1_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-024196 (BR90_TS1_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-024197 (BR90_TS1_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-024198 (BR90_TS1_TC28) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-024199 (BR90_TS1_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-024202 (BR90_TS1_TC30) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-024204 (BR90_TS1_TC31) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-024205 (BR90_TS1_TC32) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-024208 (BR90_TS2_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-024209 (BR90_TS2_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024210 (BR90_TS2_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024212 (BR90_TS2_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-024213 (BR90_TS2_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-024214 (BR90_TS2_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-024215 (BR90_TS2_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-024216 (BR90_TS2_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-024218 (BR90_TS2_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-024219 (BR90_TS2_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-024226 (BR90_TS2_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-024227 (BR90_TS2_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-024228 (BR90_TS2_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-024229 (BR90_TS2_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-024230 (BR90_TS2_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-024231 (BR90_TS2_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-024232 (BR90_TS2_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-024233 (BR90_TS2_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-024234 (BR90_TS2_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024235 (BR90_TS2_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024236 (BR90_TS2_TC21) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-024237 (BR90_TS2_TC22) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-024238 (BR90_TS2_TC23) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-024239 (BR90_TS2_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024240 (BR90_TS2_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024241 (BR90_TS2_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024243 (BR90_TS2_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024244 (BR90_TS2_TC28) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-024246 (BR90_TS2_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-024247 (BR90_TS3_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-024248 (BR90_TS3_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024249 (BR90_TS3_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024251 (BR90_TS3_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-024252 (BR90_TS3_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-024253 (BR90_TS3_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-024254 (BR90_TS3_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-024255 (BR90_TS3_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-024257 (BR90_TS3_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-024258 (BR90_TS3_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-024265 (BR90_TS3_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-024266 (BR90_TS3_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-024267 (BR90_TS3_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-024268 (BR90_TS3_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-024269 (BR90_TS3_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-024270 (BR90_TS3_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-024271 (BR90_TS3_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-024272 (BR90_TS3_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-024273 (BR90_TS3_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-024274 (BR90_TS3_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024275 (BR90_TS3_TC21) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024276 (BR90_TS3_TC22) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-024277 (BR90_TS3_TC23) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-024278 (BR90_TS3_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-024279 (BR90_TS3_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024280 (BR90_TS3_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024281 (BR90_TS3_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024283 (BR90_TS3_TC28) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024284 (BR90_TS3_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-024286 (BR90_TS3_TC30) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-024163** (BR90_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-024163.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024163.json>))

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
      "AccountNumber": "580665958378168564057039",
      "CardDiscretionaryBlockData": "831226859001298376459582612448873687532271319282441",
      "EncryptedPINBlockData": "BAB44E451E5DB637037CFA6D8B122CB8074E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "241631",
      "ApprovalNumber": "1WIVHI",  // ❌ ACTUAL "1WIVHI" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `1WIVHI` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-024163.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024163.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 94 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0IWU9L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024236</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0V3ZQR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024195</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1WIVHI</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-024163, TC-024164, TC-024165, TC-024167, TC-024168, TC-024169, TC-024170, TC-024171, TC-024173, TC-024174, TC-024181, TC-024182, TC-024183, TC-024184, TC-024185, TC-024186, TC-024187, TC-024202, TC-024204, TC-024205</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2TLMNB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024193</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2Y3D2U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024272</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3PZZAF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024232</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3YE6B7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024191</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5FOEF8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024190</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5OB9VJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024271</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>880ZJA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024197</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8B4ZRU</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-024247, TC-024248, TC-024249, TC-024251, TC-024252, TC-024253, TC-024254, TC-024255, TC-024257, TC-024258, TC-024265, TC-024266, TC-024267, TC-024268, TC-024269, TC-024283, TC-024284, TC-024286</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8MLF2O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024194 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A63RXX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024278</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BMGF8C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024240</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C7ILG9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024236 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E9DD3D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024231</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F6BZS3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024234</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HVLAG9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024277</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I5F465</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024237</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ITIKN0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024230</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J3Q2K8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024233</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J8PJAD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024199</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JM93YT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024189</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JY5N8J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024276 (step 3)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KGN47I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024194</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KZDMJ8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024274</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L6OW7G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024238</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MNYV2X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024188</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NG2T64</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024198</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O1FHGX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024196</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O8BSQD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024273</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OFN8VB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024275</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ONRP85</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024280</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PDRNOS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024281</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PXRVIK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024270</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R957C9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024241</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S45GGW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024276</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U2TBDT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024235</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UQS5LX</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-024208, TC-024209, TC-024210, TC-024212, TC-024213, TC-024214, TC-024215, TC-024216, TC-024218, TC-024219, TC-024226, TC-024227, TC-024228, TC-024229, TC-024243, TC-024244, TC-024246</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VEJHUA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024239</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X8Q2DD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024279</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZPDUOG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-024192</td></tr></tbody></table>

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

**27 test cases · 27 test data files** (27 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 17 · `requires_review` 27<br>**Example:** **TC-024197**<br>**Test case IDs:** TC-024197..TC-024199, TC-024239..TC-024241, TC-024279..TC-024281, TC-024300..TC-024302, TC-024318..TC-024320, TC-024336..TC-024338, TC-024345..TC-024346, TC-024352..TC-024353, TC-024359..TC-024360, TC-024365, TC-024370, TC-024375<br>

<details><summary>All 27 test cases (ID - name)</summary>

• **TC-024197** (BR90_TS1_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-024198 (BR90_TS1_TC28) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-024199 (BR90_TS1_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-024239 (BR90_TS2_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024240 (BR90_TS2_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024241 (BR90_TS2_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024279 (BR90_TS3_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024280 (BR90_TS3_TC26) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024281 (BR90_TS3_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024300 (BR90_TS4_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-024301 (BR90_TS4_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-024302 (BR90_TS4_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-024318 (BR90_TS5_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024319 (BR90_TS5_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024320 (BR90_TS5_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024336 (BR90_TS6_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024337 (BR90_TS6_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024338 (BR90_TS6_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024345 (BR90_TS7_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-024346 (BR90_TS7_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-024352 (BR90_TS8_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024353 (BR90_TS8_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024359 (BR90_TS9_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024360 (BR90_TS9_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024365 (BR90_TS10_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-024370 (BR90_TS11_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024375 (BR90_TS12_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-024197** (BR90_TS1_TC27) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-024197.step1.purchase.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024197.step1.purchase.json>))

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
      "AccountNumber": "859615203245461634081454",
      "CardDiscretionaryBlockData": "690324215580053146760514129365078283951632845397877",
      "EncryptedPINBlockData": "84FB82F7FAB0D65E9B51095CC9D09DAC2BFB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "241971",
      "ApprovalNumber": "880ZJA",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-024197.step2.reversal.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024197.step2.reversal.json>))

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
      "AccountNumber": "859615203245461634081454",
      "CardDiscretionaryBlockData": "690324215580053146760514129365078283951632845397877",
      "EncryptedPINBlockData": "31326F2C9C65FE94BA9A7D9C4CEB0AAA12E1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "241971",
      "ApprovalNumber": "UQRDBB",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-024197.step3.totals.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024197.step3.totals.json>))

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
      "HardwareVersion": "56OZFBT8",
      "SoftwareVersion": "YU6EGY2N",
      "FirmwareVersion": "8E830B00",
      "SequenceNumber": "241972",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-024197.step3.totals.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024197.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 27 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>27</td><td>TC-024197 (step 3), TC-024198 (step 3), TC-024199 (step 2), TC-024239 (step 3), TC-024240 (step 3), TC-024241 (step 2), TC-024279 (step 3), TC-024280 (step 3), TC-024281 (step 2), TC-024300 (step 3), TC-024301 (step 3), TC-024302 (step 2), TC-024318 (step 3), TC-024319 (step 3), TC-024320 (step 2), TC-024336 (step 3), TC-024337 (step 3), TC-024338 (step 2), TC-024345 (step 3), TC-024346 (step 2), TC-024352 (step 3), TC-024353 (step 2), TC-024359 (step 3), TC-024360 (step 2), TC-024365 (step 2), TC-024370 (step 2), TC-024375 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-024204**<br>**Test case IDs:** TC-024204, TC-024246, TC-024286<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-024204** (BR90_TS1_TC31) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-024246 (BR90_TS2_TC29) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-024286 (BR90_TS3_TC30) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-024204** (BR90_TS1_TC31) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-024204.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024204.json>))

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
      "AccountNumber": "580665958378168564057039",
      "CardDiscretionaryBlockData": "831226859001298376459582612448873687532271319282441",
      "EncryptedPINBlockData": "BAB44E451E5DB637037CFA6D8B122CB8074E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "242041",
      "ApprovalNumber": "1WIVHI",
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
          "VariableInformation": "4344"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-024204.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024204.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>3</td><td>TC-024204, TC-024246, TC-024286</td></tr></tbody></table>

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

**99 test cases · 111 test data files** (87 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 99 · `needs_client_input` 72 · `requires_review` 99<br>**Example:** **TC-024287**<br>**Test case IDs:** TC-024188, TC-024190, TC-024197, TC-024205..TC-024207, TC-024230, TC-024232, TC-024239, TC-024270, TC-024272, TC-024279, TC-024287..TC-024303, TC-024305..TC-024346, TC-024348..TC-024365, TC-024367..TC-024376<br>

<details><summary>All 99 test cases (ID - name)</summary>

• TC-024188 (BR90_TS1_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-024190 (BR90_TS1_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-024197 (BR90_TS1_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-024205 (BR90_TS1_TC32) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-024206 (BR90_TS1_TC33) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-024207 (BR90_TS1_TC34) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-024230 (BR90_TS2_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-024232 (BR90_TS2_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-024239 (BR90_TS2_TC24) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024270 (BR90_TS3_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-024272 (BR90_TS3_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-024279 (BR90_TS3_TC25) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-024287** (BR90_TS4_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-024288 (BR90_TS4_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-024289 (BR90_TS4_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-024290 (BR90_TS4_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-024291 (BR90_TS4_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-024292 (BR90_TS4_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-024293 (BR90_TS4_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-024294 (BR90_TS4_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-024295 (BR90_TS4_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-024296 (BR90_TS4_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-024297 (BR90_TS4_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-024298 (BR90_TS4_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-024299 (BR90_TS4_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-024300 (BR90_TS4_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-024301 (BR90_TS4_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-024302 (BR90_TS4_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-024303 (BR90_TS4_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-024305 (BR90_TS5_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-024306 (BR90_TS5_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024307 (BR90_TS5_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024308 (BR90_TS5_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-024309 (BR90_TS5_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-024310 (BR90_TS5_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-024311 (BR90_TS5_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024312 (BR90_TS5_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024313 (BR90_TS5_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-024314 (BR90_TS5_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-024315 (BR90_TS5_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-024316 (BR90_TS5_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024317 (BR90_TS5_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024318 (BR90_TS5_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024319 (BR90_TS5_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024320 (BR90_TS5_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024321 (BR90_TS5_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-024322 (BR90_TS5_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024323 (BR90_TS6_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-024324 (BR90_TS6_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024325 (BR90_TS6_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024326 (BR90_TS6_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-024327 (BR90_TS6_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-024328 (BR90_TS6_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-024329 (BR90_TS6_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024330 (BR90_TS6_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-024331 (BR90_TS6_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-024332 (BR90_TS6_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-024333 (BR90_TS6_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-024334 (BR90_TS6_TC13) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-024335 (BR90_TS6_TC14) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-024336 (BR90_TS6_TC15) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024337 (BR90_TS6_TC16) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024338 (BR90_TS6_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024339 (BR90_TS6_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-024340 (BR90_TS6_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024341 (BR90_TS7_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-024342 (BR90_TS7_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-024343 (BR90_TS7_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-024344 (BR90_TS7_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-024345 (BR90_TS7_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-024346 (BR90_TS7_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-024348 (BR90_TS8_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-024349 (BR90_TS8_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024350 (BR90_TS8_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024351 (BR90_TS8_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-024352 (BR90_TS8_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024353 (BR90_TS8_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024354 (BR90_TS8_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024355 (BR90_TS9_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-024356 (BR90_TS9_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-024357 (BR90_TS9_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-024358 (BR90_TS9_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-024359 (BR90_TS9_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024360 (BR90_TS9_TC6) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024361 (BR90_TS9_TC7) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-024362 (BR90_TS10_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-024363 (BR90_TS10_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-024364 (BR90_TS10_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-024365 (BR90_TS10_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-024367 (BR90_TS11_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-024368 (BR90_TS11_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-024369 (BR90_TS11_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-024370 (BR90_TS11_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024371 (BR90_TS11_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-024372 (BR90_TS12_TC1) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-024373 (BR90_TS12_TC2) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-024374 (BR90_TS12_TC3) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-024375 (BR90_TS12_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024376 (BR90_TS12_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-024287** (BR90_TS4_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-024287.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024287.json>))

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
      "AccountNumber": "305416387445082311740374",
      "CardDiscretionaryBlockData": "952534515636976203824985538920501439270590952224025",
      "EncryptedPINBlockData": "CFAEE5F3D3D2ECE70662C5FF4B6CC8A4A268",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "242871",
      "ApprovalNumber": "ZPBQ6K",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-024287.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024287.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 111 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>111</td><td>TC-024188 (step 2), TC-024190 (step 2), TC-024197 (step 2), TC-024205, TC-024206, TC-024207, TC-024230 (step 2), TC-024232 (step 2), TC-024239 (step 2), TC-024270 (step 2), TC-024272 (step 2), TC-024279 (step 2), TC-024287, TC-024288, TC-024289, TC-024290, TC-024291, TC-024292, TC-024293, TC-024293 (step 3), TC-024294, TC-024295, TC-024296, TC-024297, TC-024298, TC-024298 (step 2), TC-024299, TC-024300, TC-024301, TC-024302, TC-024303, TC-024305, TC-024306, TC-024307, TC-024308, TC-024309, TC-024310, TC-024311, TC-024311 (step 3), TC-024312, TC-024313, TC-024314, TC-024315, TC-024316, TC-024316 (step 2), TC-024317, TC-024318, TC-024319, TC-024320, TC-024321, TC-024322, TC-024323, TC-024324, TC-024325, TC-024326, TC-024327, TC-024328, TC-024329, TC-024329 (step 3), TC-024330, TC-024331, TC-024332, TC-024333, TC-024334, TC-024334 (step 2), TC-024335, TC-024336, TC-024337, TC-024338, TC-024339, TC-024340, TC-024341, TC-024342, TC-024343, TC-024344, TC-024344 (step 2), TC-024345, TC-024345 (step 2), TC-024346, TC-024348, TC-024349, TC-024350, TC-024351, TC-024351 (step 2), TC-024352, TC-024352 (step 2), TC-024353, TC-024354, TC-024355, TC-024356, TC-024357, TC-024358, TC-024358 (step 2), TC-024359, TC-024359 (step 2), TC-024360, TC-024361, TC-024362, TC-024363, TC-024364, TC-024365, TC-024367, TC-024368, TC-024369, TC-024370, TC-024371, TC-024372, TC-024373, TC-024374, TC-024375, TC-024376</td></tr></tbody></table>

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-024292**<br>**Test case IDs:** TC-024188, TC-024190, TC-024197, TC-024292..TC-024296, TC-024301, TC-024303<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-024188 (BR90_TS1_TC18) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-024190 (BR90_TS1_TC20) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-024197 (BR90_TS1_TC27) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-024292** (BR90_TS4_TC8) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-024293 (BR90_TS4_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-024294 (BR90_TS4_TC10) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-024295 (BR90_TS4_TC11) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-024296 (BR90_TS4_TC12) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-024301 (BR90_TS4_TC17) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-024303 (BR90_TS4_TC19) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-024292** (BR90_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-024292.step1.auth-only.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024292.step1.auth-only.json>))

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
      "AccountNumber": "334070241943084504273852",
      "CardDiscretionaryBlockData": "810763220036249626781773099999961924149922467636775",
      "EncryptedPINBlockData": "14F4A5E2EE57A2BD1DC369354D6F5422266E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "242921",
      "ApprovalNumber": "RMT6RA",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-024292.step2.completion.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024292.step2.completion.json>))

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
      "AccountNumber": "334070241943084504273852",
      "CardDiscretionaryBlockData": "810763220036249626781773099999961924149922467636775",
      "EncryptedPINBlockData": "DF2455E4882808FE89E513D223F7E1539E3E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "242921",
      "ApprovalNumber": "L5M8NC",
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-024292.step2.completion.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024292.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-024188 (step 2), TC-024190 (step 2), TC-024197 (step 2), TC-024292 (step 2), TC-024293 (step 2), TC-024293 (step 3), TC-024294 (step 2), TC-024295 (step 2), TC-024296 (step 2), TC-024301 (step 2), TC-024303 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-024173**<br>**Test case IDs:** TC-024173, TC-024218, TC-024257<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-024173** (BR90_TS1_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-024218 (BR90_TS2_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-024257 (BR90_TS3_TC9) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-024173** (BR90_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-024173.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024173.json>))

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
      "AccountNumber": "580665958378168564057039",
      "CardDiscretionaryBlockData": "831226859001298376459582612448873687532271319282441",
      "EncryptedPINBlockData": "BAB44E451E5DB637037CFA6D8B122CB8074E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "241731",
      "ApprovalNumber": "1WIVHI",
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
          "VariableInformation": "52269467"  // ❌ ACTUAL "52269467" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `52269467` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '52269467' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-024173.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024173.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>52269467</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-024173</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>63790801</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-024257</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>84677856</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-024218</td></tr></tbody></table>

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 4 · `requires_review` 6<br>**Example:** **TC-024344**<br>**Test case IDs:** TC-024344..TC-024345, TC-024351..TC-024352, TC-024358..TC-024359<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-024344** (BR90_TS7_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-024345 (BR90_TS7_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-024351 (BR90_TS8_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-024352 (BR90_TS8_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-024358 (BR90_TS9_TC4) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-024359 (BR90_TS9_TC5) - BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-024344** (BR90_TS7_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Optis (Omaha) Cycle Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-024344.step1.return.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024344.step1.return.json>))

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
      "AccountNumber": "676035798890012081288583",
      "CardDiscretionaryBlockData": "208336002207462674032304566017104260952644559567977",
      "EncryptedPINBlockData": "838E26766629B223E067A5F8DD5F57B89544",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "243441",
      "ApprovalNumber": "OR8GJ8",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-024344.step2.void-return.json](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_data/TD-TC-024344.step2.void-return.json>))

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
      "AccountNumber": "676035798890012081288583",
      "CardDiscretionaryBlockData": "208336002207462674032304566017104260952644559567977",
      "EncryptedPINBlockData": "2B0AEBD4E93ACCF23EA8C6B409D1B68F0871",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "243441",
      "ApprovalNumber": "CE8Y0P",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/optis_omaha_cycle_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>6</td><td>TC-024344 (step 2), TC-024345 (step 2), TC-024351 (step 2), TC-024352 (step 2), TC-024358 (step 2), TC-024359 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233113Z` · 2026-12-12 23:34 UTC
