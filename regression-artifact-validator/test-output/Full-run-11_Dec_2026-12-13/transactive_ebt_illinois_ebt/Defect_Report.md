# Full-run-11_Dec - transactive_ebt_illinois_ebt (BR67 BUYPASS ATL105 Transactive EBT (Illinois) EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/transactive_ebt_illinois_ebt](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt>) - BR `transactive_ebt_illinois_ebt` (BR67 BUYPASS ATL105 Transactive EBT (Illinois) EBT, build `full-atl105-27668b9566`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

148 TCs (137 positive / 11 negative; 60 multi-step) · 232 test data files · 84 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 148; **status_reasons:** `pending_sme` 148 · `needs_client_input` 106 · `requires_review` 147 (of 148 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 147 of these test cases (status_reasons: `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147).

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

Rules on 100%: 232/232 test data files and 148/148 test cases evaluated by 112 rules; AI review: 18/18 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**7 defects** (6 test data · 1 test design · 0 BR / scenario) in 147 test cases and 231 test data files; High 4 · Medium 2 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>147</td><td>207</td></tr>
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>105</td><td>109</td></tr>
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>24</td><td>24</td></tr>
<tr><td>4</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>5</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>55</td><td>63</td></tr>
<tr><td>6</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>8</td><td>0</td></tr>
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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-019115**<br>**Test case IDs:** TC-019115..TC-019116, TC-019118..TC-019120, TC-019122..TC-019123, TC-019127..TC-019131, TC-019133..TC-019145, TC-019148, TC-019150..TC-019157, TC-019159..TC-019161, TC-019163..TC-019164, TC-019168..TC-019171, TC-019173..TC-019183, TC-019185..TC-019186, TC-019188..TC-019190, TC-019192..TC-019194, TC-019196..TC-019197, TC-019201..TC-019204, TC-019206..TC-019217, TC-019219..TC-019220, TC-019222..TC-019224, TC-019226..TC-019228, TC-019230..TC-019231, TC-019235..TC-019238, TC-019240..TC-019251, TC-019253..TC-019254, TC-019256..TC-019261, TC-019263..TC-019283, TC-019285..TC-019296<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-019115** (BR67_TS1_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019116 (BR67_TS1_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019118 (BR67_TS1_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019119 (BR67_TS1_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019120 (BR67_TS1_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019122 (BR67_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019123 (BR67_TS1_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019127 (BR67_TS1_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019128 (BR67_TS1_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019129 (BR67_TS1_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019130 (BR67_TS1_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019131 (BR67_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019133 (BR67_TS1_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019134 (BR67_TS1_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019135 (BR67_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019136 (BR67_TS1_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019137 (BR67_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019138 (BR67_TS1_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019139 (BR67_TS1_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019140 (BR67_TS1_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019141 (BR67_TS1_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019142 (BR67_TS1_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019143 (BR67_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019144 (BR67_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019145 (BR67_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019148 (BR67_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019150 (BR67_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019151 (BR67_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019152 (BR67_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019153 (BR67_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019154 (BR67_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019155 (BR67_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019156 (BR67_TS2_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019157 (BR67_TS2_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019159 (BR67_TS2_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019160 (BR67_TS2_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019161 (BR67_TS2_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019163 (BR67_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019164 (BR67_TS2_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019168 (BR67_TS2_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019169 (BR67_TS2_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019170 (BR67_TS2_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019171 (BR67_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019173 (BR67_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019174 (BR67_TS2_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019175 (BR67_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019176 (BR67_TS2_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019177 (BR67_TS2_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019178 (BR67_TS2_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019179 (BR67_TS2_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019180 (BR67_TS2_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019181 (BR67_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019182 (BR67_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019183 (BR67_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019185 (BR67_TS2_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019186 (BR67_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019188 (BR67_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019189 (BR67_TS3_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019190 (BR67_TS3_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019192 (BR67_TS3_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019193 (BR67_TS3_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019194 (BR67_TS3_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019196 (BR67_TS3_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019197 (BR67_TS3_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019201 (BR67_TS3_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019202 (BR67_TS3_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019203 (BR67_TS3_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019204 (BR67_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019206 (BR67_TS3_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019207 (BR67_TS3_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019208 (BR67_TS3_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019209 (BR67_TS3_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019210 (BR67_TS3_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019211 (BR67_TS3_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019212 (BR67_TS3_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019213 (BR67_TS3_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019214 (BR67_TS3_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019215 (BR67_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019216 (BR67_TS3_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019217 (BR67_TS3_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019219 (BR67_TS3_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019220 (BR67_TS3_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019222 (BR67_TS3_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019223 (BR67_TS4_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019224 (BR67_TS4_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019226 (BR67_TS4_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019227 (BR67_TS4_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019228 (BR67_TS4_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019230 (BR67_TS4_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019231 (BR67_TS4_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019235 (BR67_TS4_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019236 (BR67_TS4_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019237 (BR67_TS4_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019238 (BR67_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019240 (BR67_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019241 (BR67_TS4_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019242 (BR67_TS4_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019243 (BR67_TS4_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019244 (BR67_TS4_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019245 (BR67_TS4_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019246 (BR67_TS4_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019247 (BR67_TS4_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019248 (BR67_TS4_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019249 (BR67_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019250 (BR67_TS4_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019251 (BR67_TS4_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019253 (BR67_TS4_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019254 (BR67_TS4_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019256 (BR67_TS4_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019257 (BR67_TS5_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019258 (BR67_TS5_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019259 (BR67_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019260 (BR67_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019261 (BR67_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019263 (BR67_TS6_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019264 (BR67_TS6_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019265 (BR67_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019266 (BR67_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019267 (BR67_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019268 (BR67_TS6_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019269 (BR67_TS7_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019270 (BR67_TS7_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019271 (BR67_TS7_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019272 (BR67_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019273 (BR67_TS7_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019274 (BR67_TS7_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019275 (BR67_TS8_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019276 (BR67_TS8_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019277 (BR67_TS8_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019278 (BR67_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019279 (BR67_TS8_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019280 (BR67_TS8_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019281 (BR67_TS9_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019282 (BR67_TS9_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019283 (BR67_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019285 (BR67_TS10_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019286 (BR67_TS10_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019287 (BR67_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019288 (BR67_TS10_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019289 (BR67_TS11_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019290 (BR67_TS11_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019291 (BR67_TS11_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019292 (BR67_TS11_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019293 (BR67_TS12_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019294 (BR67_TS12_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019295 (BR67_TS12_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019296 (BR67_TS12_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-019115** (BR67_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019115.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019115.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "546324348524592973381235",
      "CardDiscretionaryBlockData": "320719707387466763096538058206356669654854646184277",
      "EncryptedPINBlockData": "F7CA74D3F7B0FA3ACCF41FE7AA5FE665D50E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191151",
      "ApprovalNumber": "U2RWZR",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-019115.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019115.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-019211 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-019289, TC-019290, TC-019291, TC-019292</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-019209 (step 2), TC-019210 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-019189, TC-019190, TC-019192, TC-019193, TC-019194, TC-019196, TC-019197, TC-019201, TC-019202, TC-019203, TC-019204, TC-019206, TC-019207, TC-019207 (step 2), TC-019208, TC-019208 (step 2), TC-019209, TC-019210, TC-019211, TC-019212, TC-019212 (step 2), TC-019212 (step 3), TC-019213, TC-019213 (step 2), TC-019214, TC-019214 (step 2), TC-019214 (step 3), TC-019214 (step 4), TC-019215, TC-019215 (step 2), TC-019216, TC-019216 (step 2), TC-019217, TC-019219, TC-019220, TC-019222, TC-019269, TC-019270, TC-019271, TC-019271 (step 2), TC-019272, TC-019272 (step 2), TC-019273, TC-019274</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-019139 (step 2), TC-019177 (step 2), TC-019245 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-019281, TC-019282, TC-019283, TC-019285, TC-019286, TC-019287, TC-019288, TC-019293, TC-019294, TC-019295, TC-019296</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-019137 (step 2), TC-019138 (step 2), TC-019175 (step 2), TC-019176 (step 2), TC-019243 (step 2), TC-019244 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-019115, TC-019116, TC-019118, TC-019119, TC-019120, TC-019122, TC-019123, TC-019127, TC-019128, TC-019129, TC-019130, TC-019131, TC-019133, TC-019134, TC-019135, TC-019135 (step 2), TC-019136, TC-019136 (step 2), TC-019137, TC-019138, TC-019139, TC-019140, TC-019140 (step 2), TC-019140 (step 3), TC-019141, TC-019141 (step 2), TC-019142, TC-019142 (step 2), TC-019142 (step 3), TC-019142 (step 4), TC-019143, TC-019143 (step 2), TC-019144, TC-019144 (step 2), TC-019145, TC-019148, TC-019150, TC-019151, TC-019152, TC-019153, TC-019154, TC-019155, TC-019156, TC-019157, TC-019159, TC-019160, TC-019161, TC-019163, TC-019164, TC-019168, TC-019169, TC-019170, TC-019171, TC-019173, TC-019173 (step 2), TC-019174, TC-019174 (step 2), TC-019175, TC-019176, TC-019177, TC-019178, TC-019178 (step 2), TC-019178 (step 3), TC-019179, TC-019179 (step 2), TC-019180, TC-019180 (step 2), TC-019180 (step 3), TC-019180 (step 4), TC-019181, TC-019181 (step 2), TC-019182, TC-019182 (step 2), TC-019183, TC-019185, TC-019186, TC-019188, TC-019223, TC-019224, TC-019226, TC-019227, TC-019228, TC-019230, TC-019231, TC-019235, TC-019236, TC-019237, TC-019238, TC-019240, TC-019241, TC-019241 (step 2), TC-019242, TC-019242 (step 2), TC-019243, TC-019244, TC-019245, TC-019246, TC-019246 (step 2), TC-019246 (step 3), TC-019247, TC-019247 (step 2), TC-019248, TC-019248 (step 2), TC-019248 (step 3), TC-019248 (step 4), TC-019249, TC-019249 (step 2), TC-019250, TC-019250 (step 2), TC-019251, TC-019253, TC-019254, TC-019256, TC-019257, TC-019258, TC-019259, TC-019259 (step 2), TC-019260, TC-019260 (step 2), TC-019261, TC-019263, TC-019264, TC-019265, TC-019265 (step 2), TC-019266, TC-019266 (step 2), TC-019267, TC-019268, TC-019275, TC-019276, TC-019277, TC-019277 (step 2), TC-019278, TC-019278 (step 2), TC-019279, TC-019280</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-019115**<br>**Test case IDs:** TC-019115..TC-019116, TC-019118..TC-019120, TC-019122..TC-019123, TC-019127..TC-019131, TC-019133..TC-019145, TC-019148, TC-019150..TC-019151, TC-019156..TC-019157, TC-019159..TC-019161, TC-019163..TC-019164, TC-019168..TC-019171, TC-019173..TC-019183, TC-019185..TC-019186, TC-019188..TC-019190, TC-019192..TC-019194, TC-019196..TC-019197, TC-019201..TC-019204, TC-019206..TC-019217, TC-019219..TC-019220, TC-019222..TC-019224, TC-019226..TC-019228, TC-019230..TC-019231, TC-019235..TC-019238, TC-019240..TC-019251, TC-019253..TC-019254, TC-019256<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-019115** (BR67_TS1_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019116 (BR67_TS1_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019118 (BR67_TS1_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019119 (BR67_TS1_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019120 (BR67_TS1_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019122 (BR67_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019123 (BR67_TS1_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019127 (BR67_TS1_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019128 (BR67_TS1_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019129 (BR67_TS1_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019130 (BR67_TS1_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019131 (BR67_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019133 (BR67_TS1_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019134 (BR67_TS1_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019135 (BR67_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019136 (BR67_TS1_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019137 (BR67_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019138 (BR67_TS1_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019139 (BR67_TS1_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019140 (BR67_TS1_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019141 (BR67_TS1_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019142 (BR67_TS1_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019143 (BR67_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019144 (BR67_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019145 (BR67_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019148 (BR67_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019150 (BR67_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019151 (BR67_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019156 (BR67_TS2_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019157 (BR67_TS2_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019159 (BR67_TS2_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019160 (BR67_TS2_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019161 (BR67_TS2_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019163 (BR67_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019164 (BR67_TS2_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019168 (BR67_TS2_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019169 (BR67_TS2_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019170 (BR67_TS2_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019171 (BR67_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019173 (BR67_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019174 (BR67_TS2_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019175 (BR67_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019176 (BR67_TS2_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019177 (BR67_TS2_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019178 (BR67_TS2_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019179 (BR67_TS2_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019180 (BR67_TS2_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019181 (BR67_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019182 (BR67_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019183 (BR67_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019185 (BR67_TS2_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019186 (BR67_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019188 (BR67_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019189 (BR67_TS3_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019190 (BR67_TS3_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019192 (BR67_TS3_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019193 (BR67_TS3_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019194 (BR67_TS3_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019196 (BR67_TS3_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019197 (BR67_TS3_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019201 (BR67_TS3_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019202 (BR67_TS3_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019203 (BR67_TS3_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019204 (BR67_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019206 (BR67_TS3_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019207 (BR67_TS3_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019208 (BR67_TS3_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019209 (BR67_TS3_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019210 (BR67_TS3_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019211 (BR67_TS3_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019212 (BR67_TS3_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019213 (BR67_TS3_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019214 (BR67_TS3_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019215 (BR67_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019216 (BR67_TS3_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019217 (BR67_TS3_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019219 (BR67_TS3_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019220 (BR67_TS3_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019222 (BR67_TS3_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019223 (BR67_TS4_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019224 (BR67_TS4_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019226 (BR67_TS4_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019227 (BR67_TS4_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019228 (BR67_TS4_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019230 (BR67_TS4_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019231 (BR67_TS4_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019235 (BR67_TS4_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019236 (BR67_TS4_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019237 (BR67_TS4_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019238 (BR67_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019240 (BR67_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019241 (BR67_TS4_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019242 (BR67_TS4_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019243 (BR67_TS4_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019244 (BR67_TS4_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019245 (BR67_TS4_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019246 (BR67_TS4_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019247 (BR67_TS4_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019248 (BR67_TS4_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019249 (BR67_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019250 (BR67_TS4_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019251 (BR67_TS4_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019253 (BR67_TS4_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019254 (BR67_TS4_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019256 (BR67_TS4_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019115** (BR67_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019115.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019115.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "546324348524592973381235",
      "CardDiscretionaryBlockData": "320719707387466763096538058206356669654854646184277",
      "EncryptedPINBlockData": "F7CA74D3F7B0FA3ACCF41FE7AA5FE665D50E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191151",
      "ApprovalNumber": "U2RWZR",  // ❌ ACTUAL "U2RWZR" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `U2RWZR` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-019115.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019115.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0AG927</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019183</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1GZQ4C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019174</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2BH7EF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019249</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2MZTKU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019139</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3DO1O9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019212</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>58NT1E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019209</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5RXWT5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019173</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5VHM12</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019145</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>68JRK9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019138</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6Y0ZIQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019178</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7N8AKL</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019223, TC-019224, TC-019226, TC-019227, TC-019228, TC-019230, TC-019231, TC-019235, TC-019236, TC-019237, TC-019238, TC-019240, TC-019253, TC-019254, TC-019256</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>89JHYO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019217</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8RGUAN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019177</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9M5CSL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019248</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9TP68I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019137</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AOZAD7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019175</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BGZZY8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019242</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BQAY5D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019214</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CL5HWA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019246 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DWFGOV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019178 (step 3)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E0YASS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019179</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EDW8XG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019251</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ELF7YU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019140 (step 3)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EQ7R37</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019213</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G2XZT0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019176</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GQ8DXH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019212 (step 3)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GSC64B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019247</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GXY6W6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019141</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JRCBZ6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019181</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K4SE6C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019208</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KDC1JD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019180</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KFADVT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019246</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LINOIA</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-019156, TC-019157, TC-019159, TC-019160, TC-019161, TC-019163, TC-019164, TC-019168, TC-019169, TC-019170, TC-019171, TC-019185, TC-019186, TC-019188</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LRDUKX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019140</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N1KAWE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019243</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N3HQ4G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019136</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PJX0NT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019143</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PP4EDV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019241</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PSJ5B0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019250</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PTIHOK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019244</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q8WQMK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019210</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QCMW5Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019216</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TX9RM0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019135</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U2RWZR</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-019115, TC-019116, TC-019118, TC-019119, TC-019120, TC-019122, TC-019123, TC-019127, TC-019128, TC-019129, TC-019130, TC-019131, TC-019133, TC-019134, TC-019148, TC-019150, TC-019151</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UDOSLP</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019189, TC-019190, TC-019192, TC-019193, TC-019194, TC-019196, TC-019197, TC-019201, TC-019202, TC-019203, TC-019204, TC-019206, TC-019219, TC-019220, TC-019222</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UT7H6C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019207</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VKD9JT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019144</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VX9O2K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019142</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W8R7FE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019215</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WVU9WQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019245</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZOVEWH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019211</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZPSQ1K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019182</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-019143**<br>**Test case IDs:** TC-019143..TC-019145, TC-019181..TC-019183, TC-019215..TC-019217, TC-019249..TC-019251, TC-019260..TC-019261, TC-019266..TC-019267, TC-019272..TC-019273, TC-019278..TC-019279, TC-019283, TC-019287, TC-019291, TC-019295<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-019143** (BR67_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019144 (BR67_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019145 (BR67_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019181 (BR67_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019182 (BR67_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019183 (BR67_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019215 (BR67_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019216 (BR67_TS3_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019217 (BR67_TS3_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019249 (BR67_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019250 (BR67_TS4_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019251 (BR67_TS4_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019260 (BR67_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019261 (BR67_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019266 (BR67_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019267 (BR67_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019272 (BR67_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019273 (BR67_TS7_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019278 (BR67_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019279 (BR67_TS8_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019283 (BR67_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019287 (BR67_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019291 (BR67_TS11_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019295 (BR67_TS12_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-019143** (BR67_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019143.step1.purchase.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019143.step1.purchase.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "729715765294987440327320",
      "CardDiscretionaryBlockData": "030274770511535258660934914800654662128459762047478",
      "EncryptedPINBlockData": "B02002AA047071171A0FEA790CA61ED33916",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191431",
      "ApprovalNumber": "PJX0NT",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-019143.step2.reversal.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019143.step2.reversal.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "729715765294987440327320",
      "CardDiscretionaryBlockData": "030274770511535258660934914800654662128459762047478",
      "EncryptedPINBlockData": "0B7FE73B490F31138A649A7F3F30BBF6E44C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191431",
      "ApprovalNumber": "AK5EK4",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-019143.step3.totals.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019143.step3.totals.json>))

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
      "HardwareVersion": "LKVZ5SMO",
      "SoftwareVersion": "70Q7E7LA",
      "FirmwareVersion": "XBRU915P",
      "SequenceNumber": "191432",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-019143.step3.totals.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019143.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-019143 (step 3), TC-019144 (step 3), TC-019145 (step 2), TC-019181 (step 3), TC-019182 (step 3), TC-019183 (step 2), TC-019215 (step 3), TC-019216 (step 3), TC-019217 (step 2), TC-019249 (step 3), TC-019250 (step 3), TC-019251 (step 2), TC-019260 (step 3), TC-019261 (step 2), TC-019266 (step 3), TC-019267 (step 2), TC-019272 (step 3), TC-019273 (step 2), TC-019278 (step 3), TC-019279 (step 2), TC-019283 (step 2), TC-019287 (step 2), TC-019291 (step 2), TC-019295 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019150**<br>**Test case IDs:** TC-019150, TC-019188, TC-019222, TC-019256<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019150** (BR67_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019188 (BR67_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019222 (BR67_TS3_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019256 (BR67_TS4_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-019150** (BR67_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019150.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019150.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "546324348524592973381235",
      "CardDiscretionaryBlockData": "320719707387466763096538058206356669654854646184277",
      "EncryptedPINBlockData": "F7CA74D3F7B0FA3ACCF41FE7AA5FE665D50E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191501",
      "ApprovalNumber": "U2RWZR",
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
          "VariableInformation": "7877"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-019150.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019150.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-019150, TC-019188, TC-019222, TC-019256</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-019257**<br>**Test case IDs:** TC-019135, TC-019137, TC-019143, TC-019151..TC-019155, TC-019173, TC-019175, TC-019181, TC-019207, TC-019209, TC-019215, TC-019241, TC-019243, TC-019249, TC-019257..TC-019261, TC-019263..TC-019283, TC-019285..TC-019296<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-019135 (BR67_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019137 (BR67_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019143 (BR67_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019151 (BR67_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019152 (BR67_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019153 (BR67_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019154 (BR67_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019155 (BR67_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019173 (BR67_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019175 (BR67_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019181 (BR67_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019207 (BR67_TS3_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019209 (BR67_TS3_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019215 (BR67_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019241 (BR67_TS4_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019243 (BR67_TS4_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019249 (BR67_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-019257** (BR67_TS5_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019258 (BR67_TS5_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019259 (BR67_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019260 (BR67_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019261 (BR67_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019263 (BR67_TS6_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019264 (BR67_TS6_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019265 (BR67_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019266 (BR67_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019267 (BR67_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019268 (BR67_TS6_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019269 (BR67_TS7_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019270 (BR67_TS7_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019271 (BR67_TS7_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019272 (BR67_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019273 (BR67_TS7_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019274 (BR67_TS7_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019275 (BR67_TS8_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019276 (BR67_TS8_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019277 (BR67_TS8_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019278 (BR67_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019279 (BR67_TS8_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019280 (BR67_TS8_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019281 (BR67_TS9_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019282 (BR67_TS9_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019283 (BR67_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019285 (BR67_TS10_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019286 (BR67_TS10_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019287 (BR67_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019288 (BR67_TS10_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019289 (BR67_TS11_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019290 (BR67_TS11_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019291 (BR67_TS11_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019292 (BR67_TS11_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019293 (BR67_TS12_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019294 (BR67_TS12_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019295 (BR67_TS12_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019296 (BR67_TS12_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-019257** (BR67_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019257.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019257.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "142999517050682834947341",
      "CardDiscretionaryBlockData": "129261390063606655563077610124266523330420467638589",
      "EncryptedPINBlockData": "18560D8781A4514C612369679CE70A66BECC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "192571",
      "ApprovalNumber": "5WJQJE",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-019257.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019257.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-019135 (step 2), TC-019137 (step 2), TC-019143 (step 2), TC-019151, TC-019152, TC-019153, TC-019154, TC-019155, TC-019173 (step 2), TC-019175 (step 2), TC-019181 (step 2), TC-019207 (step 2), TC-019209 (step 2), TC-019215 (step 2), TC-019241 (step 2), TC-019243 (step 2), TC-019249 (step 2), TC-019257, TC-019258, TC-019259, TC-019259 (step 2), TC-019260, TC-019260 (step 2), TC-019261, TC-019263, TC-019264, TC-019265, TC-019265 (step 2), TC-019266, TC-019266 (step 2), TC-019267, TC-019268, TC-019269, TC-019270, TC-019271, TC-019271 (step 2), TC-019272, TC-019272 (step 2), TC-019273, TC-019274, TC-019275, TC-019276, TC-019277, TC-019277 (step 2), TC-019278, TC-019278 (step 2), TC-019279, TC-019280, TC-019281, TC-019282, TC-019283, TC-019285, TC-019286, TC-019287, TC-019288, TC-019289, TC-019290, TC-019291, TC-019292, TC-019293, TC-019294, TC-019295, TC-019296</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019122**<br>**Test case IDs:** TC-019122, TC-019163, TC-019196, TC-019230<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019122** (BR67_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019163 (BR67_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019196 (BR67_TS3_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019230 (BR67_TS4_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-019122** (BR67_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019122.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019122.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "546324348524592973381235",
      "CardDiscretionaryBlockData": "320719707387466763096538058206356669654854646184277",
      "EncryptedPINBlockData": "F7CA74D3F7B0FA3ACCF41FE7AA5FE665D50E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191221",
      "ApprovalNumber": "U2RWZR",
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
          "VariableInformation": "72703947"  // ❌ ACTUAL "72703947" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `72703947` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '72703947' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-019122.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019122.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>00205384</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019230</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>22834099</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019196</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>72703947</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019122</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>80218702</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019163</td></tr></tbody></table>

</details>

---

## Defect 7: Step message label does not match the transaction actually sent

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-019259**<br>**Test case IDs:** TC-019259..TC-019260, TC-019265..TC-019266, TC-019271..TC-019272, TC-019277..TC-019278<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-019259** (BR67_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019260 (BR67_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019265 (BR67_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019266 (BR67_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019271 (BR67_TS7_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019272 (BR67_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019277 (BR67_TS8_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019278 (BR67_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019259** (BR67_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019259.step1.return.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019259.step1.return.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "466426534119928445100259",
      "CardDiscretionaryBlockData": "810967487899045872896477931502215097670348835501230",
      "EncryptedPINBlockData": "9BF58A6E2C950EBC86480FB58354E9F6F2E9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "192591",
      "ApprovalNumber": "GVFTBH",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-019259.step2.void-return.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019259.step2.void-return.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "466426534119928445100259",
      "CardDiscretionaryBlockData": "810967487899045872896477931502215097670348835501230",
      "EncryptedPINBlockData": "D7FEC2988057D7FEE629BD2ACAB46D5ED385",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "192591",
      "ApprovalNumber": "H8ZEF1",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-019259 (step 2), TC-019260 (step 2), TC-019265 (step 2), TC-019266 (step 2), TC-019271 (step 2), TC-019272 (step 2), TC-019277 (step 2), TC-019278 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233149Z` · 2026-12-12 23:35 UTC
