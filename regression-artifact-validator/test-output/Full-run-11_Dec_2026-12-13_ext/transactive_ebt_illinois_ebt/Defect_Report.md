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

Rules on 100%: 232/232 test data files and 148/148 test cases evaluated by 142 rules; AI review: 32/32 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**14 defects** (12 test data · 2 test design · 0 BR / scenario) in 147 test cases and 231 test data files; High 9 · Medium 4 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>3</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>75</td><td>105</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>24</td><td>24</td></tr>
<tr><td>5</td><td><code>D-FLD-011</code> WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>6</td><td><code>D-FLD-012</code> WIC Product Data is not a Total Length followed by WIC subelements</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>8</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>9</td><td><code>D-PRG-009</code> Transaction type not supported for EBT processing</td><td>Test design defect</td><td>High</td><td>5</td><td>0</td></tr>
<tr><td>10</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>55</td><td>63</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>13</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>14</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>8</td><td>0</td></tr>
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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-019115**<br>**Test case IDs:** TC-019115..TC-019116, TC-019118..TC-019120, TC-019122..TC-019123, TC-019127..TC-019131, TC-019133..TC-019145, TC-019148, TC-019150..TC-019157, TC-019159..TC-019161, TC-019163..TC-019164, TC-019168..TC-019171, TC-019173..TC-019183, TC-019185..TC-019186, TC-019188, TC-019257..TC-019261, TC-019263..TC-019268, TC-019281..TC-019283, TC-019285..TC-019288<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-019115** (BR67_TS1_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019116 (BR67_TS1_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019118 (BR67_TS1_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019119 (BR67_TS1_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019120 (BR67_TS1_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019122 (BR67_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019123 (BR67_TS1_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019127 (BR67_TS1_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019128 (BR67_TS1_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019129 (BR67_TS1_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019130 (BR67_TS1_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019131 (BR67_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019133 (BR67_TS1_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019134 (BR67_TS1_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019135 (BR67_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019136 (BR67_TS1_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019137 (BR67_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019138 (BR67_TS1_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019139 (BR67_TS1_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019140 (BR67_TS1_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019141 (BR67_TS1_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019142 (BR67_TS1_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019143 (BR67_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019144 (BR67_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019145 (BR67_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019148 (BR67_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019150 (BR67_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019151 (BR67_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019152 (BR67_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019153 (BR67_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019154 (BR67_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019155 (BR67_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019156 (BR67_TS2_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019157 (BR67_TS2_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019159 (BR67_TS2_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019160 (BR67_TS2_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019161 (BR67_TS2_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019163 (BR67_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019164 (BR67_TS2_TC7) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019168 (BR67_TS2_TC8) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019169 (BR67_TS2_TC9) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019170 (BR67_TS2_TC10) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019171 (BR67_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019173 (BR67_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019174 (BR67_TS2_TC13) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019175 (BR67_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019176 (BR67_TS2_TC15) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019177 (BR67_TS2_TC16) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019178 (BR67_TS2_TC17) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019179 (BR67_TS2_TC18) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019180 (BR67_TS2_TC19) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019181 (BR67_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019182 (BR67_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019183 (BR67_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019185 (BR67_TS2_TC23) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019186 (BR67_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019188 (BR67_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019257 (BR67_TS5_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019258 (BR67_TS5_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019259 (BR67_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019260 (BR67_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019261 (BR67_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019263 (BR67_TS6_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019264 (BR67_TS6_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019265 (BR67_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019266 (BR67_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019267 (BR67_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019268 (BR67_TS6_TC6) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019281 (BR67_TS9_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019282 (BR67_TS9_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019283 (BR67_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019285 (BR67_TS10_TC1) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019286 (BR67_TS10_TC2) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019287 (BR67_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019288 (BR67_TS10_TC4) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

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
      "CardDiscretionaryBlockData": "320719707387466763096538058206356669654854646184277",  // ❌ ACTUAL "320719707387466763096538058206356669654854646184277" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `320719707387466763096538058206356669654854646184277` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-019115.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019115.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>007973368651366307167934323923178063555783228748290</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019267</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>024501228159381118254537854519372803932486043453866</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019260, TC-019260 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>030274770511535258660934914800654662128459762047478</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019143, TC-019143 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>031765327272268835502451292440908611175780324250837</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019144, TC-019144 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>037441761173663531803286959911712363613510240185661</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019152</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>052522403631181300288844531705456398996796256707821</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019283</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>086586868006404570187359549915778968786234773190194</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019281</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>129261390063606655563077610124266523330420467638589</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019257</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>136106526726602135699557817469712255200528188147824</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019266, TC-019266 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>166378698208317737689920366095673619435776816932385</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019136, TC-019136 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>191478858748700088841647010634717546803528169231180</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019264</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>200215922066913593381146724234920040125048850991112</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019179, TC-019179 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>201567373464945739835190641817975851646182583701508</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019154</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>218403851758994085486621466896717745375382417872827</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019174, TC-019174 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>288898937290040051052873462046989394381338477918148</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019137, TC-019137 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>291667982079765282491394473560650886525745552186352</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019151</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>303638369246334792944888348025961841161637975811062</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019138, TC-019138 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>311971889426059872143340726400503724253688735603088</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019135, TC-019135 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>320719707387466763096538058206356669654854646184277</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-019115, TC-019118, TC-019119, TC-019120, TC-019122, TC-019123, TC-019127, TC-019128, TC-019129, TC-019130, TC-019133, TC-019134, TC-019148, TC-019150</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>345276511588978349346083586956218865616377355283224</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019282</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>359858227449218388022079919825769444575303999300893</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019181, TC-019181 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>408331775869014690863029332837890076796411477918196</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-019156, TC-019159, TC-019160, TC-019161, TC-019163, TC-019164, TC-019168, TC-019169, TC-019170, TC-019185, TC-019186, TC-019188</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>450457447219120502263392591234047996884787959476879</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019265, TC-019265 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>456199301470978473132828124792294427486492479507479</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019258</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>465112346117888815239730380125210080152586839239558</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019175, TC-019175 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>470908525635180729250393881587711232610259954582856</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019141, TC-019141 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>501399517920483588322107606561007953535871865110139</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019183</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>512615415565553994350459072416630354520551281870222</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019261</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>545928970324737534069290675315908394216665932536931</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019155</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>553684311460775455759816017584103707607167667209855</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019140, TC-019140 (step 2), TC-019140 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>570981551570570792553335508190424261104470804453358</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019139</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>639514471641835434928837783482436447617098228115223</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019180, TC-019180 (step 2), TC-019180 (step 3), TC-019180 (step 4)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>672448395733654491560595527232174354027782423353632</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019178, TC-019178 (step 2), TC-019178 (step 3)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>684063709189024908766540233867405387852302963597651</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019171</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>717266846817479147950531282364117847797697215111187</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019177</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>734710148241707032297143264224487917879483846398976</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019145</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>737067305960975621121196708515639234270287387113277</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019131</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>739458812168702473138061452394350029829141783996827</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019182, TC-019182 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>793897491637027718185009298093097333753458360256851</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019142, TC-019142 (step 2), TC-019142 (step 3), TC-019142 (step 4)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807901244251909404082865952928812593264274753174085</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019116</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>810967487899045872896477931502215097670348835501230</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019259, TC-019259 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>870476721283320615458235250339228975779492192695208</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019176, TC-019176 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>871882803029689408692941584348585272898689795536415</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019286</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>900206736796717587928856311587736585403242117436140</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019287</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>902881362078532408949958360199663824434175186264200</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019139 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>926546121362162452465412020503065493120282752986612</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019285, TC-019288</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>928298075576334836558296743661073174163212486326644</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019263, TC-019268</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>929927684211713299791643085551737149541026106199832</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019173, TC-019173 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>944954054761094230845429684895026103363488603614830</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019177 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>964218023870852810453985066833747604329303161985120</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019157</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>967196647101134562788986591708083561884409566128702</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019153</td></tr></tbody></table>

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

## Defect 5: WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019131**<br>**Test case IDs:** TC-019131, TC-019171, TC-019204, TC-019238<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019131** (BR67_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019171 (BR67_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019204 (BR67_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019238 (BR67_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-019131** (BR67_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019131.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019131.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "104818558093651969365600",
      "CardDiscretionaryBlockData": "737067305960975621121196708515639234270287387113277",
      "EncryptedPINBlockData": "1BF2717E3E829B4B568BD85B75EE9091543C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191311",
      "ApprovalNumber": "U2RWZR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5283358875",
      "WICDiscountAmount": "0000000000000000000000000000000017658654",  // ❌ ACTUAL "0000000000000000000000000000000017658654" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "6IWEFEYMFZ7Q04YG9K10M9V378BOFC9C7XHCSAPZKTQ2C70FVVNWWAQX4R2WMWL5XP3RKLCO8OCQHENXRX0M7PZ4BWWWWLAZE1JA8U5EI63HLC6LCCB32LBB3J95RMYM0FIWVI5CRTQF6GUWR3UP84FGY3VA83F23FSQR3XMODYWO3NYRCQMKLJCK9VCVF246U4CDMS2DUV7BME5T5XQBUT0K62MMZF6NCB5Z4I3HA9ACNA8CWMUOLGSRWKY28HOFYMA54TOSSB6E8795SCZCXG880AM3KPN60OIUIW9T9D4FBV7NVKBK2ANJHKCHJHHRWOKJFI37ODGCV8VBU2Q5YFOCRPBNTUF4FDM6LG7PAFVHB3DWZSYJENSLZT6Y0DW9VHRWN3PF7JDBY0I4W4NKEKUQG8FTV12QXSBHWHWVJFOYLUY8DCM0QJ4SECRAOLGSXS0KOEPXN65MTWTRW7V87V3ZUWLTFBACPO3CWMCXFWDGO37WX1XL9FHZ8Z7K9AG0YEOHXLT06BVW9THKDLKGKQ9FJQJOZN7H4TCDORCNC8XYTSK6NADXCDLCHHJ2BSXLLEGB0QAFADWECBCR6NHS1J4RPR2AZORRVE0WQ1PBKFPPGCC90FQ42YLJ43BAZ9RRMM787JMNR6QNJQV90WFUAMKXADKC8QTQDO1GEWSVXTHX7FVNRA6F88XYVD6SFBS60RAMNFYO0PD0LHTHWNM8Q7Y8OLKAHJLC6KFVZKZ3JKF7NS99AQ2TP3BRH6SBNE64VTSA5BRPWF9IRUSEKP9J738YBF9KBEXVXDHSG2KOMVIE1KMYB95LYW0SR6ZUEXAGMD7LKU976YC0XXY3W41CKMU0NZ863SMRF4E3IDSSZGMHR7OXXTYMM80IC87MWVFYM26DJA1HPS787IF3BAJSV9DZU1J875H3S1BS3024DL36LC7IBJ9FLUCVP3L5XEHB1XO1I17WZKVH79MI1NWOAY787RH3Z14EA6RV6PGNEDHV6K3CE88OJGYZ4HGV74X4O6P64T9OHR9X5M6CXJN17MRQV8T4RKNK5TARD6K7D5KV9XF9YH2RD5ACC6I4I80QEVLO19MR6K0SXL83IKIR3HOM27M9TBPQQFVG70YE2UTRYQA8RXTKU7LW018ZVZWW7XETA8IBEL2FUTM88G94VKLSUXHG7VG9W7Q15A77YEOIFS004LQGM2AM4ZH5SGD0E5C0WEH7TWT6DLVB66QCIU8N3J5IN1HBITKQ4EYJS3AO25OPJF36O3OYJ0GYCF3PBJ2C12YN11I0J1NGLNCGM7EZYNZ6T6TB0L1NB2D6TT25BRVKEJ60YH0G1FEJLVYG2TIZ4LNLTREI0KJ3AOTVG8MNGMKANQKLCY40N8Y066JLB1KXTCZD0P47BUFKLOXN2RJVTN8C3WASSFSNTHY8ZDJZJ1L81BTSXDM6S347XU1H5A9ISRQ325GI0ZJRRWOANC8UG9P5CFCOGR7U7272H8TQB7I20WS0PAREQ1EVPOZGHRY0SH27ZTGQZ4KJE5MOEQO76RTCQOWKVYNTBX55HVSDXPR1WYSF99JJUW7PZX9WEKVQWXHDFQJG45804DT97WJB55YCC4WRPYWT3VITNQ812NBEAO4W78HGPRZYHS7XDF8LUONLCQUR79Q67E7AOLROGDL2WVOFNOFAWE9Q8B9VY0Q8QPPDJL9XBG1XWU2S10XTEQ5PSI7DRQ67GWTZAWAQ6C052XSOR2C6B0MW78Q116AUBBMF8Y1TRW3H13E8XNC0J60HCF5KPVF5SREKM4XEPGLZZ98RDJHX8N1BOTF1CQJMRLABB4JF6JG9GYKXU2Z5O5REYHLO138LDCY7WMB45N6TVQZDX2U43SUBPW4Q8P3LPR0X2KKBCSKHLCQCQ2GFDVVJLGJAD8PEDRX3E4U7CUW1ZQZI23CG92LGYMU8V2HFYRFRTH1T2P1BM831NRK44UHQZ64TQ6X04C42U9I3AVUOZLOE9Z6AEN6SKE4W8R2VTCE2WCS3UFDVSLMKJ7U5Z9CDWYIUH6ZQWGMQX4IZ1CB6T22BV3HBKIECN5PSVTCG4ML0JGMDH1FABD1PLTJL6O07AHHHUJY05NHBVOE7723R5BJKSR7TO7ET0IDSIW7M9OKLNDE612VN4OQNJCYOC98AH3UNZ24O5ASV38OE6D5WKKUTFE4EPVKB5Y5USL43UHHCCXATD6FU7DEEBOMVHZM6T6OYV4F5NJEUTE3M5Z4TVAGGAUQYKYZ84O4SDOJ8I1XPKZXJWWX2RTCQQRU5D9BISX7CFO8XJCQG9JYTFOUQQX04SB9YC661WY7KR54DOSLQ44UC9WE2R5WU4H36IDLII32S2T6AAA1C91NQRNKJ5ZT5OJ3P85AEDWU0GXZ3YFER5ORNDJYIVYRU25FQP4CQH18EQV3HGFY2WSUMI4551GT6GXOVKCFL7HDUGU2YTGM8BCQD9RJLYCU729JMPOBA96VAOPSSSG1HSO5XPX87JH21WGH6FM2N5VSGLG13WGJ4NMKN65F60T0M36F9A5LQLJB017XWI76J7C42ZP07Y608L2C24LILRXG9XBNDN9NLAJULNMGGN1T3IJZ430C6KWATV59ATL4PLVJAK4MJBSWY4UNI3MQVHES9BDCYHE1AZEF6C9TK76SP8HYKKAXSM67ZTODXFJPDQFJR4PWDGDA7RL8OMJTHIEP8B5ALAYYYKI8QI2H90DVOWZ3B1YYNAAOIEI2HIC88O9OCL854HYCZIDVXAO7Z6GUIO3TKFHQIFEY4C9OC790OLK5DSEBWCK6B43ZJTWG1B9PF60IQD4F6DPCM7Q5CSVH31A8NNUEVU7IRBK4ZDHERMAOAR3CAQX6KCOTKP9OAGGMOFII94WQRFHBF6SASPRCDH552EX099YPJ2XDN0DH9HWJ87CCMFTIXC2EI46UY9NNIWZ537V9J4WPDEO5VI25QRJ81B5CAAGDN8D9J9O28D019R8GCQ4TR",
      "EBTProgramData": ""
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000017658654` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-019131.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019131.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000012176467</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019171</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000017658654</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019131</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000032564958</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019238</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000094110415</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019204</td></tr></tbody></table>

</details>

---

## Defect 6: WIC Product Data is not a Total Length followed by WIC subelements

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019131**<br>**Test case IDs:** TC-019131, TC-019171, TC-019204, TC-019238<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019131** (BR67_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019171 (BR67_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019204 (BR67_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019238 (BR67_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-019131** (BR67_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019131.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019131.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "104818558093651969365600",
      "CardDiscretionaryBlockData": "737067305960975621121196708515639234270287387113277",
      "EncryptedPINBlockData": "1BF2717E3E829B4B568BD85B75EE9091543C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191311",
      "ApprovalNumber": "U2RWZR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5283358875",
      "WICDiscountAmount": "0000000000000000000000000000000017658654",
      "WICProductData": "6IWEFEYMFZ7Q04YG9K10M9V378BOFC9C7XHCSAPZKTQ2C70FVVNWWAQX4R2WMWL5XP3RKLCO8OCQHENXRX0M7PZ4BWWWWLAZE1JA8U5EI63HLC6LCCB32LBB3J95RMYM0FIWVI5CRTQF6GUWR3UP84FGY3VA83F23FSQR3XMODYWO3NYRCQMKLJCK9VCVF246U4CDMS2DUV7BME5T5XQBUT0K62MMZF6NCB5Z4I3HA9ACNA8CWMUOLGSRWKY28HOFYMA54TOSSB6E8795SCZCXG880AM3KPN60OIUIW9T9D4FBV7NVKBK2ANJHKCHJHHRWOKJFI37ODGCV8VBU2Q5YFOCRPBNTUF4FDM6LG7PAFVHB3DWZSYJENSLZT6Y0DW9VHRWN3PF7JDBY0I4W4NKEKUQG8FTV12QXSBHWHWVJFOYLUY8DCM0QJ4SECRAOLGSXS0KOEPXN65MTWTRW7V87V3ZUWLTFBACPO3CWMCXFWDGO37WX1XL9FHZ8Z7K9AG0YEOHXLT06BVW9THKDLKGKQ9FJQJOZN7H4TCDORCNC8XYTSK6NADXCDLCHHJ2BSXLLEGB0QAFADWECBCR6NHS1J4RPR2AZORRVE0WQ1PBKFPPGCC90FQ42YLJ43BAZ9RRMM787JMNR6QNJQV90WFUAMKXADKC8QTQDO1GEWSVXTHX7FVNRA6F88XYVD6SFBS60RAMNFYO0PD0LHTHWNM8Q7Y8OLKAHJLC6KFVZKZ3JKF7NS99AQ2TP3BRH6SBNE64VTSA5BRPWF9IRUSEKP9J738YBF9KBEXVXDHSG2KOMVIE1KMYB95LYW0SR6ZUEXAGMD7LKU976YC0XXY3W41CKMU0NZ863SMRF4E3IDSSZGMHR7OXXTYMM80IC87MWVFYM26DJA1HPS787IF3BAJSV9DZU1J875H3S1BS3024DL36LC7IBJ9FLUCVP3L5XEHB1XO1I17WZKVH79MI1NWOAY787RH3Z14EA6RV6PGNEDHV6K3CE88OJGYZ4HGV74X4O6P64T9OHR9X5M6CXJN17MRQV8T4RKNK5TARD6K7D5KV9XF9YH2RD5ACC6I4I80QEVLO19MR6K0SXL83IKIR3HOM27M9TBPQQFVG70YE2UTRYQA8RXTKU7LW018ZVZWW7XETA8IBEL2FUTM88G94VKLSUXHG7VG9W7Q15A77YEOIFS004LQGM2AM4ZH5SGD0E5C0WEH7TWT6DLVB66QCIU8N3J5IN1HBITKQ4EYJS3AO25OPJF36O3OYJ0GYCF3PBJ2C12YN11I0J1NGLNCGM7EZYNZ6T6TB0L1NB2D6TT25BRVKEJ60YH0G1FEJLVYG2TIZ4LNLTREI0KJ3AOTVG8MNGMKANQKLCY40N8Y066JLB1KXTCZD0P47BUFKLOXN2RJVTN8C3WASSFSNTHY8ZDJZJ1L81BTSXDM6S347XU1H5A9ISRQ325GI0ZJRRWOANC8UG9P5CFCOGR7U7272H8TQB7I20WS0PAREQ1EVPOZGHRY0SH27ZTGQZ4KJE5MOEQO76RTCQOWKVYNTBX55HVSDXPR1WYSF99JJUW7PZX9WEKVQWXHDFQJG45804DT97WJB55YCC4WRPYWT3VITNQ812NBEAO4W78HGPRZYHS7XDF8LUONLCQUR79Q67E7AOLROGDL2WVOFNOFAWE9Q8B9VY0Q8QPPDJL9XBG1XWU2S10XTEQ5PSI7DRQ67GWTZAWAQ6C052XSOR2C6B0MW78Q116AUBBMF8Y1TRW3H13E8XNC0J60HCF5KPVF5SREKM4XEPGLZZ98RDJHX8N1BOTF1CQJMRLABB4JF6JG9GYKXU2Z5O5REYHLO138LDCY7WMB45N6TVQZDX2U43SUBPW4Q8P3LPR0X2KKBCSKHLCQCQ2GFDVVJLGJAD8PEDRX3E4U7CUW1ZQZI23CG92LGYMU8V2HFYRFRTH1T2P1BM831NRK44UHQZ64TQ6X04C42U9I3AVUOZLOE9Z6AEN6SKE4W8R2VTCE2WCS3UFDVSLMKJ7U5Z9CDWYIUH6ZQWGMQX4IZ1CB6T22BV3HBKIECN5PSVTCG4ML0JGMDH1FABD1PLTJL6O07AHHHUJY05NHBVOE7723R5BJKSR7TO7ET0IDSIW7M9OKLNDE612VN4OQNJCYOC98AH3UNZ24O5ASV38OE6D5WKKUTFE4EPVKB5Y5USL43UHHCCXATD6FU7DEEBOMVHZM6T6OYV4F5NJEUTE3M5Z4TVAGGAUQYKYZ84O4SDOJ8I1XPKZXJWWX2RTCQQRU5D9BISX7CFO8XJCQG9JYTFOUQQX04SB9YC661WY7KR54DOSLQ44UC9WE2R5WU4H36IDLII32S2T6AAA1C91NQRNKJ5ZT5OJ3P85AEDWU0GXZ3YFER5ORNDJYIVYRU25FQP4CQH18EQV3HGFY2WSUMI4551GT6GXOVKCFL7HDUGU2YTGM8BCQD9RJLYCU729JMPOBA96VAOPSSSG1HSO5XPX87JH21WGH6FM2N5VSGLG13WGJ4NMKN65F60T0M36F9A5LQLJB017XWI76J7C42ZP07Y608L2C24LILRXG9XBNDN9NLAJULNMGGN1T3IJZ430C6KWATV59ATL4PLVJAK4MJBSWY4UNI3MQVHES9BDCYHE1AZEF6C9TK76SP8HYKKAXSM67ZTODXFJPDQFJR4PWDGDA7RL8OMJTHIEP8B5ALAYYYKI8QI2H90DVOWZ3B1YYNAAOIEI2HIC88O9OCL854HYCZIDVXAO7Z6GUIO3TKFHQIFEY4C9OC790OLK5DSEBWCK6B43ZJTWG1B9PF60IQD4F6DPCM7Q5CSVH31A8NNUEVU7IRBK4ZDHERMAOAR3CAQX6KCOTKP9OAGGMOFII94WQRFHBF6SASPRCDH552EX099YPJ2XDN0DH9HWJ87CCMFTIXC2EI46UY9NNIWZ537V9J4WPDEO5VI25QRJ81B5CAAGDN8D9J9O28D019R8GCQ4TR",  // ❌ ACTUAL "6IWEFEYMFZ7Q04YG9K10M9V378BOFC9C7XHCSAPZKTQ2C70FVVNWWAQX4R2WMWL5XP3RKLCO8OCQHENXRX0M7PZ4BWWWWLAZE1JA8U5EI63HLC6LCCB32LBB3J95RMYM0FIWVI5CRTQF6GUWR3UP84FGY3VA83F23FSQR3XMODYWO3NYRCQMKLJCK9VCVF246U4CDMS2DUV7BME5T5XQBUT0K62MMZF6NCB5Z4I3HA9ACNA8CWMUOLGSRWKY28HOFYMA54TOSSB6E8795SCZCXG880AM3KPN60OIUIW9T9D4FBV7NVKBK2ANJHKCHJHHRWOKJFI37ODGCV8VBU2Q5YFOCRPBNTUF4FDM6LG7PAFVHB3DWZSYJENSLZT6Y0DW9VHRWN3PF7JDBY0I4W4NKEKUQG8FTV12QXSBHWHWVJFOYLUY8DCM0QJ4SECRAOLGSXS0KOEPXN65MTWTRW7V87V3ZUWLTFBACPO3CWMCXFWDGO37WX1XL9FHZ8Z7K9AG0YEOHXLT06BVW9THKDLKGKQ9FJQJOZN7H4TCDORCNC8XYTSK6NADXCDLCHHJ2BSXLLEGB0QAFADWECBCR6NHS1J4RPR2AZORRVE0WQ1PBKFPPGCC90FQ42YLJ43BAZ9RRMM787JMNR6QNJQV90WFUAMKXADKC8QTQDO1GEWSVXTHX7FVNRA6F88XYVD6SFBS60RAMNFYO0PD0LHTHWNM8Q7Y8OLKAHJLC6KFVZKZ3JKF7NS99AQ2TP3BRH6SBNE64VTSA5BRPWF9IRUSEKP9J738YBF9KBEXVXDHSG2KOMVIE1KMYB95LYW0SR6ZUEXAGMD7LKU976YC0XXY3W41CKMU0NZ863SMRF4E3IDSSZGMHR7OXXTYMM80IC87MWVFYM26DJA1HPS787IF3BAJSV9DZU1J875H3S1BS3024DL36LC7IBJ9FLUCVP3L5XEHB1XO1I17WZKVH79MI1NWOAY787RH3Z14EA6RV6PGNEDHV6K3CE88OJGYZ4HGV74X4O6P64T9OHR9X5M6CXJN17MRQV8T4RKNK5TARD6K7D5KV9XF9YH2RD5ACC6I4I80QEVLO19MR6K0SXL83IKIR3HOM27M9TBPQQFVG70YE2UTRYQA8RXTKU7LW018ZVZWW7XETA8IBEL2FUTM88G94VKLSUXHG7VG9W7Q15A77YEOIFS004LQGM2AM4ZH5SGD0E5C0WEH7TWT6DLVB66QCIU8N3J5IN1HBITKQ4EYJS3AO25OPJF36O3OYJ0GYCF3PBJ2C12YN11I0J1NGLNCGM7EZYNZ6T6TB0L1NB2D6TT25BRVKEJ60YH0G1FEJLVYG2TIZ4LNLTREI0KJ3AOTVG8MNGMKANQKLCY40N8Y066JLB1KXTCZD0P47BUFKLOXN2RJVTN8C3WASSFSNTHY8ZDJZJ1L81BTSXDM6S347XU1H5A9ISRQ325GI0ZJRRWOANC8UG9P5CFCOGR7U7272H8TQB7I20WS0PAREQ1EVPOZGHRY0SH27ZTGQZ4KJE5MOEQO76RTCQOWKVYNTBX55HVSDXPR1WYSF99JJUW7PZX9WEKVQWXHDFQJG45804DT97WJB55YCC4WRPYWT3VITNQ812NBEAO4W78HGPRZYHS7XDF8LUONLCQUR79Q67E7AOLROGDL2WVOFNOFAWE9Q8B9VY0Q8QPPDJL9XBG1XWU2S10XTEQ5PSI7DRQ67GWTZAWAQ6C052XSOR2C6B0MW78Q116AUBBMF8Y1TRW3H13E8XNC0J60HCF5KPVF5SREKM4XEPGLZZ98RDJHX8N1BOTF1CQJMRLABB4JF6JG9GYKXU2Z5O5REYHLO138LDCY7WMB45N6TVQZDX2U43SUBPW4Q8P3LPR0X2KKBCSKHLCQCQ2GFDVVJLGJAD8PEDRX3E4U7CUW1ZQZI23CG92LGYMU8V2HFYRFRTH1T2P1BM831NRK44UHQZ64TQ6X04C42U9I3AVUOZLOE9Z6AEN6SKE4W8R2VTCE2WCS3UFDVSLMKJ7U5Z9CDWYIUH6ZQWGMQX4IZ1CB6T22BV3HBKIECN5PSVTCG4ML0JGMDH1FABD1PLTJL6O07AHHHUJY05NHBVOE7723R5BJKSR7TO7ET0IDSIW7M9OKLNDE612VN4OQNJCYOC98AH3UNZ24O5ASV38OE6D5WKKUTFE4EPVKB5Y5USL43UHHCCXATD6FU7DEEBOMVHZM6T6OYV4F5NJEUTE3M5Z4TVAGGAUQYKYZ84O4SDOJ8I1XPKZXJWWX2RTCQQRU5D9BISX7CFO8XJCQG9JYTFOUQQX04SB9YC661WY7KR54DOSLQ44UC9WE2R5WU4H36IDLII32S2T6AAA1C91NQRNKJ5ZT5OJ3P85AEDWU0GXZ3YFER5ORNDJYIVYRU25FQP4CQH18EQV3HGFY2WSUMI4551GT6GXOVKCFL7HDUGU2YTGM8BCQD9RJLYCU729JMPOBA96VAOPSSSG1HSO5XPX87JH21WGH6FM2N5VSGLG13WGJ4NMKN65F60T0M36F9A5LQLJB017XWI76J7C42ZP07Y608L2C24LILRXG9XBNDN9NLAJULNMGGN1T3IJZ430C6KWATV59ATL4PLVJAK4MJBSWY4UNI3MQVHES9BDCYHE1AZEF6C9TK76SP8HYKKAXSM67ZTODXFJPDQFJR4PWDGDA7RL8OMJTHIEP8B5ALAYYYKI8QI2H90DVOWZ3B1YYNAAOIEI2HIC88O9OCL854HYCZIDVXAO7Z6GUIO3TKFHQIFEY4C9OC790OLK5DSEBWCK6B43ZJTWG1B9PF60IQD4F6DPCM7Q5CSVH31A8NNUEVU7IRBK4ZDHERMAOAR3CAQX6KCOTKP9OAGGMOFII94WQRFHBF6SASPRCDH552EX099YPJ2XDN0DH9HWJ87CCMFTIXC2EI46UY9NNIWZ537V9J4WPDEO5VI25QRJ81B5CAAGDN8D9J9O28D019R8GCQ4TR" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
      "EBTProgramData": ""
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `6IWEFEYMFZ7Q04YG9K10M9V378BOFC9C7XHCSAPZKTQ2C70FVVNWWAQX4R2WMWL5XP3RKLCO8OCQHENXRX0M7PZ4BWWWWLAZE1JA8U5EI63HLC6LCCB32LBB3J95RMYM0FIWVI5CRTQF6GUWR3UP84FGY3VA83F23FSQR3XMODYWO3NYRCQMKLJCK9VCVF246U4CDMS2DUV7BME5T5XQBUT0K62MMZF6NCB5Z4I3HA9ACNA8CWMUOLGSRWKY28HOFYMA54TOSSB6E8795SCZCXG880AM3KPN60OIUIW9T9D4FBV7NVKBK2ANJHKCHJHHRWOKJFI37ODGCV8VBU2Q5YFOCRPBNTUF4FDM6LG7PAFVHB3DWZSYJENSLZT6Y0DW9VHRWN3PF7JDBY0I4W4NKEKUQG8FTV12QXSBHWHWVJFOYLUY8DCM0QJ4SECRAOLGSXS0KOEPXN65MTWTRW7V87V3ZUWLTFBACPO3CWMCXFWDGO37WX1XL9FHZ8Z7K9AG0YEOHXLT06BVW9THKDLKGKQ9FJQJOZN7H4TCDORCNC8XYTSK6NADXCDLCHHJ2BSXLLEGB0QAFADWECBCR6NHS1J4RPR2AZORRVE0WQ1PBKFPPGCC90FQ42YLJ43BAZ9RRMM787JMNR6QNJQV90WFUAMKXADKC8QTQDO1GEWSVXTHX7FVNRA6F88XYVD6SFBS60RAMNFYO0PD0LHTHWNM8Q7Y8OLKAHJLC6KFVZKZ3JKF7NS99AQ2TP3BRH6SBNE64VTSA5BRPWF9IRUSEKP9J738YBF9KBEXVXDHSG2KOMVIE1KMYB95LYW0SR6ZUEXAGMD7LKU976YC0XXY3W41CKMU0NZ863SMRF4E3IDSSZGMHR7OXXTYMM80IC87MWVFYM26DJA1HPS787IF3BAJSV9DZU1J875H3S1BS3024DL36LC7IBJ9FLUCVP3L5XEHB1XO1I17WZKVH79MI1NWOAY787RH3Z14EA6RV6PGNEDHV6K3CE88OJGYZ4HGV74X4O6P64T9OHR9X5M6CXJN17MRQV8T4RKNK5TARD6K7D5KV9XF9YH2RD5ACC6I4I80QEVLO19MR6K0SXL83IKIR3HOM27M9TBPQQFVG70YE2UTRYQA8RXTKU7LW018ZVZWW7XETA8IBEL2FUTM88G94VKLSUXHG7VG9W7Q15A77YEOIFS004LQGM2AM4ZH5SGD0E5C0WEH7TWT6DLVB66QCIU8N3J5IN1HBITKQ4EYJS3AO25OPJF36O3OYJ0GYCF3PBJ2C12YN11I0J1NGLNCGM7EZYNZ6T6TB0L1NB2D6TT25BRVKEJ60YH0G1FEJLVYG2TIZ4LNLTREI0KJ3AOTVG8MNGMKANQKLCY40N8Y066JLB1KXTCZD0P47BUFKLOXN2RJVTN8C3WASSFSNTHY8ZDJZJ1L81BTSXDM6S347XU1H5A9ISRQ325GI0ZJRRWOANC8UG9P5CFCOGR7U7272H8TQB7I20WS0PAREQ1EVPOZGHRY0SH27ZTGQZ4KJE5MOEQO76RTCQOWKVYNTBX55HVSDXPR1WYSF99JJUW7PZX9WEKVQWXHDFQJG45804DT97WJB55YCC4WRPYWT3VITNQ812NBEAO4W78HGPRZYHS7XDF8LUONLCQUR79Q67E7AOLROGDL2WVOFNOFAWE9Q8B9VY0Q8QPPDJL9XBG1XWU2S10XTEQ5PSI7DRQ67GWTZAWAQ6C052XSOR2C6B0MW78Q116AUBBMF8Y1TRW3H13E8XNC0J60HCF5KPVF5SREKM4XEPGLZZ98RDJHX8N1BOTF1CQJMRLABB4JF6JG9GYKXU2Z5O5REYHLO138LDCY7WMB45N6TVQZDX2U43SUBPW4Q8P3LPR0X2KKBCSKHLCQCQ2GFDVVJLGJAD8PEDRX3E4U7CUW1ZQZI23CG92LGYMU8V2HFYRFRTH1T2P1BM831NRK44UHQZ64TQ6X04C42U9I3AVUOZLOE9Z6AEN6SKE4W8R2VTCE2WCS3UFDVSLMKJ7U5Z9CDWYIUH6ZQWGMQX4IZ1CB6T22BV3HBKIECN5PSVTCG4ML0JGMDH1FABD1PLTJL6O07AHHHUJY05NHBVOE7723R5BJKSR7TO7ET0IDSIW7M9OKLNDE612VN4OQNJCYOC98AH3UNZ24O5ASV38OE6D5WKKUTFE4EPVKB5Y5USL43UHHCCXATD6FU7DEEBOMVHZM6T6OYV4F5NJEUTE3M5Z4TVAGGAUQYKYZ84O4SDOJ8I1XPKZXJWWX2RTCQQRU5D9BISX7CFO8XJCQG9JYTFOUQQX04SB9YC661WY7KR54DOSLQ44UC9WE2R5WU4H36IDLII32S2T6AAA1C91NQRNKJ5ZT5OJ3P85AEDWU0GXZ3YFER5ORNDJYIVYRU25FQP4CQH18EQV3HGFY2WSUMI4551GT6GXOVKCFL7HDUGU2YTGM8BCQD9RJLYCU729JMPOBA96VAOPSSSG1HSO5XPX87JH21WGH6FM2N5VSGLG13WGJ4NMKN65F60T0M36F9A5LQLJB017XWI76J7C42ZP07Y608L2C24LILRXG9XBNDN9NLAJULNMGGN1T3IJZ430C6KWATV59ATL4PLVJAK4MJBSWY4UNI3MQVHES9BDCYHE1AZEF6C9TK76SP8HYKKAXSM67ZTODXFJPDQFJR4PWDGDA7RL8OMJTHIEP8B5ALAYYYKI8QI2H90DVOWZ3B1YYNAAOIEI2HIC88O9OCL854HYCZIDVXAO7Z6GUIO3TKFHQIFEY4C9OC790OLK5DSEBWCK6B43ZJTWG1B9PF60IQD4F6DPCM7Q5CSVH31A8NNUEVU7IRBK4ZDHERMAOAR3CAQX6KCOTKP9OAGGMOFII94WQRFHBF6SASPRCDH552EX099YPJ2XDN0DH9HWJ87CCMFTIXC2EI46UY9NNIWZ537V9J4WPDEO5VI25QRJ81B5CAAGDN8D9J9O28D019R8GCQ4TR` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with '6IWE'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-019131.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019131.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>1X695VO58H5RAQU56CSR0ALMDFVF0T6IVN13PGQD3MEE7FXB377934V9RNUSWO07NV54EP4CMAJ6FOEUGV9366I83VH3HI74H0ERJAMSEN9AZCBXAPGCCBLQYHOIPOBNSHVSD8JJ20VMRCDQZQ5U01Q9ECMSJM1GXMMHP66LDNF1U77MY0EZYK9QP5H60W29BEJJA5YP3V3ZFT8VQQORVA9MDGTVQSL6OTRDSVSX5W1NDC7X19G079QBS6RLKQAQ4XJBRE1XRIGJB96FOGXCY5DXZH61H2D1Z7MVUQ28AZQ81K5QHD0WXPAJSS19J9ESUF09KR4XFLRBS3QWE3XO7CY1RW4QXI57F6AI4B80KC6CU0S7H42ZO6YXHP603QV6GX9OMWS01ZSW34HMG1YXSPKF6VKRF4G1S46NUKVV90ZZQXOWNSAJ5SARBZG3N9WFU2JP9UC3FDIKQC5G0AARMVDE80U5XWXW91CHONEJC5JM1B7ILE4X2YUW033Y8K6LBZ9W82LMC5ZR6HYAZ6HSGFZ1PPZ4D7RAFJDHH739GZEKYJFBC7VTVB05XZ7NOTJ0LFGHCYBIIBGOLBKABENJ4QEMQ2NL16GCHGXP5IORDC48JCYCOVREIUBBLLB4EFGX05C69DGIM8KL99UHQ3RTYD6FRWZ8KIYPXXL5BIDLT0789ZSFVXLHZFI1XED9658VXD8E3SHTI9Q0MHCXGPC0CBJAPCSLSZ1WI887NGSYF8S7R0K5D2ZVX18Y5HDHVSWDXRJMHGNZ7S3OJKMDBQVKGQO5L6O7GYAO8NJ7H8I41GOFDBU2PTR9TC6GSQBBMXUX1WFFG54Q0JBPK4IXVZXA9SMDKZ5371INL653XGDIKVT4MXVLMPL9AGVVQX8YG1U2Y8PSLU2LY5NVZUVSU17SEU2VEMSU3Y6GDFXGSZOSTPJ7TFODWFD43FMZ77D71D7LWV88J2E05BAV1CY6M84E32LM3S0Y8GQGK6FBIDOA5OPKUQ5WXS0464W86NFFL03LWWVWB1GDHGNLEMT4XQPF99YTLZ90GXNZQUGWE8D5NV0ARH7NMFJDN4SWPM1AAGBGLYRJTW8ANYAWIYSSIT9W178RCFP0R8Q3UYXF4GH0MZUHK6U8SH29AXAXSD0ZS56F7L32755XZ87CR3JGMYMS3QMX9Z7QONM8FTSK838J4JMKAF3659JFX6NEFBEI6SC2CYHRJ190ADZ42OBB5ZFALIHNE3035GXH38937KC17YS1LNV1J4KOYQHUD7ZJ30Q5C204SYPQSSF30BP81DULGPQQN70O9516HNTG9K541WTOSVYGHOLYCRUMZYDHTRYJQB5ER0PLUCP682TNV1Q6236B04YAF17V3Z8BLMUR454K24L974NJQPTZJACYU9CW3JTST2QDOOZR8LP3X5EJLO3CCHVLBE4KBZQGCP2G4MTUT5HXS14NPCYCM9P10W8JNKL22O8AIMXKO1W49XZNOYUYUQAAT04HJZQQEUUSHWLFW84EEB2YYLE0JD4EH3OUNQ00A13EGJ0P7WS4UIXMS95CBXY7N7YUXUM86A6LKFFOUOU5CDW1B4LHUJA1FKG7P87CTA0BO0G6311CA29JJ7RXQENTGZYM2HB348SJH7TVPFNCO0E2F1X3BYPJZYNYXD0AHDCDENEWXRAYFAAJVFQ8QWQMJQYVDWKJR0TI8YXJZD5VDWRWSX8JGJUD77XDLW3MUU7Z0ON1DHIIFQ6WR7PAUB8B67QKDMGR48JDT2NM9TOHPPRPDND2RPAPK6J4Y6SY03FIKGLNWLKXWKNIY9QY8HSZOJZXT3M6RKKK9PZAI7RRX5EQH868QQ87F96DVPKSZ2ZID69O5GH10FQLUCSLSHFIBFTPI2332A18A3585JOPOTD76W1QJ5LA7MCSZ5QGP9QN6WJVFNGQSN775NU3OP7FNBR2XBORDXW5UCDITDKPJ302SC3GG743RM25S3PQVINRLUOOAS03GVNR206NLI6EIO1HY92YK8C4LQZODKLMSAC9G965TX9LIWXIUXF670PPQ0JKYXB8LX1PV1SIFTZFQOBK2O5171GSU8J4284K9MKWJ3PJTFX4D59284GKLXP1YE2W5QLU9UMR7JUJFG8DR72XOIWU0OP66N5XX02TH48WIDAEZYK2Z2LMSUQ0OMJ0M0MHTAX2NZ64K59EAZKZBQ9F6CL9RPN9R2KZ25HIQVHNMMP5FEGJHNPZX1UKQDONVPEH4CNI4PAHOYDS8ISS5FFCZL055WI0TIQRWBCBZLISC6LL0AUEP6QENYXA8XTIB09WI09RBUGSHI9JAMJ3RIC1XJHF2E73591NKPZW7270S8JP0V7LOVDGGRUD9W6P1EL761RB6YV7VKEE15CGJZI1YCCUYN69B1MI3SUL89VD6TAMIV0G1PRONT4UGAGRXLLE1I7Y4JS2XDX38GB5VQK1P0Q6WT1MZRT788B3LTEWV73UAQVKCZU6Q213YLFJS5HGOP333DCYVYUMZZQX4DBSVUNNBYLEIEHJ1I11AFZGRACELKPOSE9TDX8YVMV5YHDJXTKNHDUGP0CIWVDTEM6NJO8LYRKWVI8TJVJA3ON3VBITYS593FN7NBQ9XDEXZ94H8GTO3BXD212DB8IE5PDF70583VAEZ7SVROAP6N9U769978SWVDVYXQTDKBA83Z9O08EORTCFAMX4XQ9BE88DTFXNK7N5QADE1ULBBVCUTWEJN9PX85X3DE0OW6GJ17CL6UHANDTC0U861UNXB9DFKIN505HS501K9WP9PU03BCKY00P5WXE8O1XXTQ62MRPEOWX4CI2GA8K35Z21IS9ZO09L95L5B95UYTYVT3CFR3HSO0JC6UA5SN6HB5OVH0AX4HY8VGKB5AK1VWI5LLN0Z1EBO3HCBYSDPYNQ3OJD4OVCHAZI89TEHTUND8D3FXJYP6C70DLUGGNS2XY5VEREFJZY57FRY9TEB5AOT41FHGLE7</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019171</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>5WHWPZ1LFRICMC37ZWEJQOL7KY2TIVPJR4REPARYKO06772IE0GMLN770VP6NJ6S15RKF2CKYTKB7PMIIG4SHU45DPI8F4WANABLF81XDZGK0Z9TVW809XJ9LMCOOZTDDX95IBQPOXHQDNTF653KS46SX66V3YF642UUW3TG427YCQ26QB97FOSZQH45NCNV9H6ZKA5GAVWYI9YESSH3JG18EK4NK6XDK5C0AGF3AV66OJZ0P3IWUUJ3E8SEYPDCVRL386G7XC6MU6HQNE8TXQI3P5VDSWS3ZQTRVD9SI9KR4SI6HRO8UHWLUWZ9BS1C6EMWLLAOTHVAGI8P1VTJYZ4W18TCF40YMX5RZ1BBM34SQJC0RGKM8CCLW7WV4335AL0MYLCCURAB0CSCBRHNW6EQM1UWOLWAGUI3AR807MCI6OK0W1KNZ51BC0XI2D0FPMG6H8LGA2W1K221SFJ4R4YKJNEO22R1JQMS2KBKFO035X3XDY3NNBYQFW4N67SQWX3EUJIDOISDKKXBUOPA73QSV9VWI8JMOIZ44BBTBSB6GHUWGA9JUTQKBTQIUNF9ML2HYFBMX1LDEHINGJR47D86KWW3I6LAMBUQJ6B7P9B9539WVLXCAID6KV5D0TGUX3X9U1YQROQAHBRU0U0SL4IICUVHHM0NXAWWH915UMY6HBNKZUO1AGD1WT7C2QOFA7ZSNMTI52FWLVYB6559W8A3EXN4QGKQQDV053F87KSVIX7QXPQ04RUKMF2R7NMFUYS9N2D55AT6FDNVOX1QNTYOLKZCJK8K4Q8AJXLHZDNEBGR7PT1E02N5W5N8I95AOPXP1CZPYTC0LAAN4FZX7ECFYDM6HEDQI75E3EPDBO4OTSDUTCOB2LH6YROEI5C803QWH95G62IKLQCRPSYTRA2Q6F4NY5JIXT1E3AZ3YXK3ELR94H7P4WBSXS7WPR9F6PEM6DALCQFYMUGL1H1DK5MW47D9P6R1KL6GXUBR4KC4KVZQ3Q68GA6WHZC5GCPTIMAI9I4AX3O5JJ89FDA5LK4HT895R9U835P5RCQ238FQB8E660ACJMKCRYIJ0NSDIAJD5YOHGVS9IQ9JBNOPU1QEFZ674FI05JFXNEKW32WT7TVXT3XP9CFY0OSRS188YEX0ZUJTEF04FRX82KQU83IJIT5VAUET2IDU6VKOCE44T1LOHIOS6BDNGRD6TN7VC2LRB8KXTR1UKAQ549L856MCO21P433QS3SDN523D4YW313G6RONWRXOBB3RSYIZYPMJZ9IUH2OAXGBKSS457EB24EUTCCX0HXFY3HZBKCJKO9AF1NTRB6YP7BCX6ZEBHCSPTNVVR3H2KMPYBZ8I03REXRP5MPVNPLGNT6Z88P7NYER94A4B0MJDK6ANQF4LRX23DM7INISEZ9BXT99Y102Z9HIITZJVZ8RVSUU1WVVPPGE5U9MSR7PBQBETF5USPZTO6HOVCG0IBI0HWX7RP0ZSCUKYPCPNN2MM4CNRG2FZHR1CXTSHLR4N6GNR1GUV8CZK4MPEE412OM6Z63AASMMOE142TD6RJUGEDFPA1KOYZRYCGVR6H6CGKA8G79LIGSKH265WBYBRHHLJMWW5EHQOYNRMUENTBL02UEFHWETPL5IKWC28MTV7HAO11MA48C0N8UWC3D9VYFE9SVEE5MUZTFXHC6IBI2TIN5FH83J0QR9743LTYG9LLRLM3DYQHYLNIH6XAGN405XE655UB18IO5QONTT05F5ECAK0LJGHQTONKIO22Y9YSKQPQK76F3WUSZ26AXCN2QDJ79PUJSZBUAOWQF5OMDLKNS3MD665M5HFCKBU04ZXIRVKO8DAGP1UIRXJ2XZQPB4T4347Q5F3UG31GNE8MYV1LPYPCCXJIZGXIV8Q08JI99WQSHGY13MS9SPSMAFE0PB3ZT9T5EK7X1CI1BMRRZ554T304A24OMSP76JBYR5ACN3XF14Q2YN45VIOCC0WC3MYDEYFYNN56S4Z27QNQGRMKJXLX6LQV55M3MGTXL3VO7CSNQRCSOEH4JOCZQVOLKBFPTII3EPPBV1NKN40FW9C04HBC1J7QSB1DT2UM29U6HHEGJB52XF0HNDQYM0UBIHIVICV69WXC7B4BSDKSOD74CBPAAOSA3WCXZFQQ9UR0YJHMJ2R03L9CKXJ0FYKDT6A6QSAB8KERZYOZH9TZVIWWPRN6BLE7QDJUIT41Z2VDSKCO70AXI8TVD95HT085OIBLRRA6A8EPO79TA43SNVAXEZUU0SJJIT7YSDN1AQMJOEQ1APCOB6U8QTPDEJODVKFN6CTUZLX1MO91D6D2Y3G3IHQI8SVLV9EQOJW0I6L7QM7R7L3K0ZHPFVJ7T41J6QKOKVTX1PSC2DEEYYF0OH2YD643Q6N48ZML7WY9P5WF3H8DJL6DK6OCJGB7XUGKHLJZ1O0PG5EUNGXIEQIEXFHLGZ258HLI7QRLHZY9S8K1QKTTYYZ2S5DFCNH2A6MA64KK3FCZGMW9BAKTICMUU7BW61QC8VU6P7HSJ2GMNHCKR92SPPDW92KP0OIIGM31W01299E9FRA91G43IZJSKK66ZE0H99DUWAJ6EZ0FJFYX0TLUPXQEZNWZEUCS8FBP2TCRYTK636BD008L3HD4LXGH80WGNOJE1MH0XDGX0XINEEEKQLSJ3FAS0P54ZNBYQPVPIRHFE43G04BXO09THUZNRFL2HBZRFLWGXKAWMZXN2PQJ0GIVIQCVEQU9HILPB8JHEJFHKFS3NA1DZKIME3I56OJF0K0M8Z47I96NG0P8B0H9PTKX62ERQC7Y28BN2M89B0WGA4OBDXKQWM0GGWWXLI1JHZELOA4R94ILFME6R1MVKH35GG0GHFGMX9BGJY5GZTII8O688BDMH4P4Z6GDJHBG50K5XMUX9OYXO7ZDYGQAYX7ND8EFAKU28A2MAO8GELDMOXTJ4ZPVPMYLGOTF5SJ6O280U121GOCDGFKM</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019238</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>6IWEFEYMFZ7Q04YG9K10M9V378BOFC9C7XHCSAPZKTQ2C70FVVNWWAQX4R2WMWL5XP3RKLCO8OCQHENXRX0M7PZ4BWWWWLAZE1JA8U5EI63HLC6LCCB32LBB3J95RMYM0FIWVI5CRTQF6GUWR3UP84FGY3VA83F23FSQR3XMODYWO3NYRCQMKLJCK9VCVF246U4CDMS2DUV7BME5T5XQBUT0K62MMZF6NCB5Z4I3HA9ACNA8CWMUOLGSRWKY28HOFYMA54TOSSB6E8795SCZCXG880AM3KPN60OIUIW9T9D4FBV7NVKBK2ANJHKCHJHHRWOKJFI37ODGCV8VBU2Q5YFOCRPBNTUF4FDM6LG7PAFVHB3DWZSYJENSLZT6Y0DW9VHRWN3PF7JDBY0I4W4NKEKUQG8FTV12QXSBHWHWVJFOYLUY8DCM0QJ4SECRAOLGSXS0KOEPXN65MTWTRW7V87V3ZUWLTFBACPO3CWMCXFWDGO37WX1XL9FHZ8Z7K9AG0YEOHXLT06BVW9THKDLKGKQ9FJQJOZN7H4TCDORCNC8XYTSK6NADXCDLCHHJ2BSXLLEGB0QAFADWECBCR6NHS1J4RPR2AZORRVE0WQ1PBKFPPGCC90FQ42YLJ43BAZ9RRMM787JMNR6QNJQV90WFUAMKXADKC8QTQDO1GEWSVXTHX7FVNRA6F88XYVD6SFBS60RAMNFYO0PD0LHTHWNM8Q7Y8OLKAHJLC6KFVZKZ3JKF7NS99AQ2TP3BRH6SBNE64VTSA5BRPWF9IRUSEKP9J738YBF9KBEXVXDHSG2KOMVIE1KMYB95LYW0SR6ZUEXAGMD7LKU976YC0XXY3W41CKMU0NZ863SMRF4E3IDSSZGMHR7OXXTYMM80IC87MWVFYM26DJA1HPS787IF3BAJSV9DZU1J875H3S1BS3024DL36LC7IBJ9FLUCVP3L5XEHB1XO1I17WZKVH79MI1NWOAY787RH3Z14EA6RV6PGNEDHV6K3CE88OJGYZ4HGV74X4O6P64T9OHR9X5M6CXJN17MRQV8T4RKNK5TARD6K7D5KV9XF9YH2RD5ACC6I4I80QEVLO19MR6K0SXL83IKIR3HOM27M9TBPQQFVG70YE2UTRYQA8RXTKU7LW018ZVZWW7XETA8IBEL2FUTM88G94VKLSUXHG7VG9W7Q15A77YEOIFS004LQGM2AM4ZH5SGD0E5C0WEH7TWT6DLVB66QCIU8N3J5IN1HBITKQ4EYJS3AO25OPJF36O3OYJ0GYCF3PBJ2C12YN11I0J1NGLNCGM7EZYNZ6T6TB0L1NB2D6TT25BRVKEJ60YH0G1FEJLVYG2TIZ4LNLTREI0KJ3AOTVG8MNGMKANQKLCY40N8Y066JLB1KXTCZD0P47BUFKLOXN2RJVTN8C3WASSFSNTHY8ZDJZJ1L81BTSXDM6S347XU1H5A9ISRQ325GI0ZJRRWOANC8UG9P5CFCOGR7U7272H8TQB7I20WS0PAREQ1EVPOZGHRY0SH27ZTGQZ4KJE5MOEQO76RTCQOWKVYNTBX55HVSDXPR1WYSF99JJUW7PZX9WEKVQWXHDFQJG45804DT97WJB55YCC4WRPYWT3VITNQ812NBEAO4W78HGPRZYHS7XDF8LUONLCQUR79Q67E7AOLROGDL2WVOFNOFAWE9Q8B9VY0Q8QPPDJL9XBG1XWU2S10XTEQ5PSI7DRQ67GWTZAWAQ6C052XSOR2C6B0MW78Q116AUBBMF8Y1TRW3H13E8XNC0J60HCF5KPVF5SREKM4XEPGLZZ98RDJHX8N1BOTF1CQJMRLABB4JF6JG9GYKXU2Z5O5REYHLO138LDCY7WMB45N6TVQZDX2U43SUBPW4Q8P3LPR0X2KKBCSKHLCQCQ2GFDVVJLGJAD8PEDRX3E4U7CUW1ZQZI23CG92LGYMU8V2HFYRFRTH1T2P1BM831NRK44UHQZ64TQ6X04C42U9I3AVUOZLOE9Z6AEN6SKE4W8R2VTCE2WCS3UFDVSLMKJ7U5Z9CDWYIUH6ZQWGMQX4IZ1CB6T22BV3HBKIECN5PSVTCG4ML0JGMDH1FABD1PLTJL6O07AHHHUJY05NHBVOE7723R5BJKSR7TO7ET0IDSIW7M9OKLNDE612VN4OQNJCYOC98AH3UNZ24O5ASV38OE6D5WKKUTFE4EPVKB5Y5USL43UHHCCXATD6FU7DEEBOMVHZM6T6OYV4F5NJEUTE3M5Z4TVAGGAUQYKYZ84O4SDOJ8I1XPKZXJWWX2RTCQQRU5D9BISX7CFO8XJCQG9JYTFOUQQX04SB9YC661WY7KR54DOSLQ44UC9WE2R5WU4H36IDLII32S2T6AAA1C91NQRNKJ5ZT5OJ3P85AEDWU0GXZ3YFER5ORNDJYIVYRU25FQP4CQH18EQV3HGFY2WSUMI4551GT6GXOVKCFL7HDUGU2YTGM8BCQD9RJLYCU729JMPOBA96VAOPSSSG1HSO5XPX87JH21WGH6FM2N5VSGLG13WGJ4NMKN65F60T0M36F9A5LQLJB017XWI76J7C42ZP07Y608L2C24LILRXG9XBNDN9NLAJULNMGGN1T3IJZ430C6KWATV59ATL4PLVJAK4MJBSWY4UNI3MQVHES9BDCYHE1AZEF6C9TK76SP8HYKKAXSM67ZTODXFJPDQFJR4PWDGDA7RL8OMJTHIEP8B5ALAYYYKI8QI2H90DVOWZ3B1YYNAAOIEI2HIC88O9OCL854HYCZIDVXAO7Z6GUIO3TKFHQIFEY4C9OC790OLK5DSEBWCK6B43ZJTWG1B9PF60IQD4F6DPCM7Q5CSVH31A8NNUEVU7IRBK4ZDHERMAOAR3CAQX6KCOTKP9OAGGMOFII94WQRFHBF6SASPRCDH552EX099YPJ2XDN0DH9HWJ87CCMFTIXC2EI46UY9NNIWZ537V9J4WPDEO5VI25QRJ81B5CAAGDN8D9J9O28D019R8GCQ4TR</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019131</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>SA4J89812B1U9Q428FSP546UGZT7CPXTRDGA6B78TWO4PB0VHCYFY4XMDD5KDKD4W70F0EEBX4DSHCKJU3SU4U9BM1C5QRFREFBCNQQUCJC7FG6TDCGCY4V703UHJSGCA0KTW6KY66RRM0VLN7BLDI617NL80NJZUSL1MWCAX2BRWOMVT1ROG20P4BHV8M52M6R050XFEFF26IB7PEBFEYRTAJQ8FWXRQ0Y69AFYPBFAZBWNTDL8BV32FA7Y5M67BMFW29026CYPUIZ932ZU7N6SPP0ENOLO851UX0WGKZE5DSEUWEUYICE4OAR7S0KBRFW8DSSDWLTCISDMKRBPJLHYLRD4B1WG6T5TCCWQJP201LVYF733XXIU7QI5PUVXUHVDI5XCE4233LXNBLLFIIA8G234YWLFKR2BLF6UOB5V0OBW9PE60TFKM3A75EV7024BQYII8J9LDCYN9XOQGTYAXF59POKI4QXK5GWB3Y1T3MEPZQHBTUF66B0SIA3X2TZ0B2JCOQCTIOGL8QIW7GC295M0YCHEHI6EXUNRNX3USBGXHBEH9O6XI13P6WL4DVOVOY6MMLE9M2LXO0IKVJYWBT8RX0AWTU3GPY069NAVZIXJKPCUSB4E5WT5GPXOX6BAVBPKEWC8T2OH0TH78Q0L3LWYIP5HTOZHNCV49BU738E8A8DTHUQUASWCYQ76I81BAXK4OCI743QRPFKOKMEPPKYN6LAQ60CVTJNQQRWN64CR6E8HBT1SQ1MMHDBG7AZGQO8J1WXDJH9D61ONIIWSVYWGIBMLTBA5RF1Z3VXXAWA5NK58601QP1DWDO5YG8YAZH3EY0RQQDAF8XVPV7PFI21G4F8W8GP29OQ315R8FGG76LJ7YLALQB8GIQ822E24CTOJPXKSKCDLUSSV79S9MNR5QECA0WRFY5PHHD8H03JKJLPIZFX4N0UCZ81BKOWXYFN0KT8CU0QPAKDT8P86LAGCDEXZ2LUYMKS2MIUCQJFJM3MAAJX5X7TJPULP5TAFPMRPDRBDWERIFHDGG44LTWS7MBYZA68YYAEZ6E6GPYZRTOHZECC7ACPXP8KNPBGUOQOAQC1KX2ED5UO5P8YZ7E8YVZDBPTPGZZHRHFUGEW85B6GPFL927PWMXASXVIGH1QRAY65SBPWOWIECXB20RCD78WIAF37U9S2KGJ1UL59L3TVWITH49SVA0B2282KLAM1WIB80K6WOYN7AZW415V8ESWKWCWJYVGBX5HOD5HZ7TTJRCWZYHW57R0KE8G64SOM6BXIV8FSES3LJSUCXITQHJ2VBF9QKFWKOOVA4HMFOP3G5B0X0MZ985IO80VESFJZDKXEVFWM0893T04JBYRO4WC9BRWE6UIAO265S4LC6SO99VOQCDJYQ07RA59H9JNEACE9B6Y6VNUWR2J49XGYHIYH94I7S97Y4QWO2A39A1BC4T2P4RX0P9Y97ZK88V2EM8MRFHL4K76R94XWG46N1AEWAUBUQVCQUQ3BFTPORLORKC9WMC9TWSYO3X2JSBOISQRR72VEWX687VKDX5EMVK3NSVL5O946K30JIN6S6PZQPNGSAQYIML6FE0L6P8KTCJ1XW28HZ4BZ4IHH7FXBCV75H29YDY9T2CCPKB76I2M0ZEV939Y51P4ISPLLME810K277ADIR1AR2GLPOUBFXRBDS2AWBWSD6UWC0BQWOPKO5D0SBLT6UTMWHQKYGQV1RTIHHGK6TZNDMZF9VJFXDHEEQ7NBMOE6KM8H7CZC3EVWLKH0WOQ6PMANJLO89KW0M2QMT5232KUFFVYH1263VOP5PKHU2Q0B56JHYXP5AGCWLZOE536MFEVR8NCT5WRTVBOMO0A8EBBZ462CTWSUYMVGVLJAUDNZCDH7B1468OUZJBXXUXYPZXTW3NVAKOG5UQKBM7WHC5BUJHZ7YSG1TFXQJGFS5T70I1SPCGXY4JWG9RVEFRK54T7TBIDRKJ6CJGM8IKT72QISP65D4NGL0JBAYQ9GKBPNCTDMZ8BLE7JHSR15BCBRBDZ9ST5J8ECBN9ZPEENG5FC76ZZUZPG4U1JBWIWNSGJ06FHE1EALPNIFT8JTVU363476ZYWLRK81OUD09VCUKLGCPXB893ZOLZZWVJH8C3HDUQAXDS65N80Z9QCP7G2UO151A19Y9585XL984LEE2GX9LD1NM79KO7FBEDRY7MF1F10L7IFH4R36IVF87WEZZWZHRUNZG1NFGOO9NGYYVMUZ0N9KUMA3909P8GXON6AJN80J5NPVAD7DZUZ2XU7E9IG1TSA7TGA8Y60BTCQVNAFTZA6YNM83UEZYHZUFFAXQTD1DA7EXXTGNT5AVRONHVO975XRQPZ1FVP883CXB219TS4U7WXOJ4OIGQ2ZARGM3L9NDFUZVHY9RBQRAOC2ZXP8N4JHHQ5XSPCFP6NP9NYJX3RFUEUX8VXVEQAUGY1SUWHZNC50ZV1XW05SRADJMULT09A1UY3WOPFPI773T8DQRUCEP73CLYEHNEUVA5PXCTRS1ZJWHR9NB0E0FD0LCTAAE6ES9CUUGVYK61N8UE0ZXV1ZX1K3VY1TPPXUUR88S7GVQFY8Y317F5F6ZT3RA5VWY679B6O88SPNOD5RFFUPRS3LWM47738AUDXRG8SFWS2BSXS1UJCSLTB7EG5RVMDLDMMQX0YLKZN32WD2JOLRTAG5B1WZ55DBUD72CAM8UPTP8X89GZ448ETYVYK618CDXDUC4J2EAVC4JB4DTENFM0B3WFHA5Y9FN30KNJJGTTQDX9AUB5EF07CI16L12UU9PLPLYYAD4RM4RRE9W36BHG6G3AWQF1AV0T17YF8NE8J6GWODN2120C9BNO4BAMP073AVIGZKTMBV3HVT2CKJLKA4KY77XV4UCC2AIGYLTK74MKO86B4UJDM1OI656TXSZQD78TN5F25P3HP7WBMA16PG6AVX5O4C6FTTJ21ET5608CXQLUZOI418IIG</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019204</td></tr></tbody></table>

</details>

---

## Defect 7: Variable Information Length is not the 3-digit length of its Variable Information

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

## Defect 8: NFC Payment Tokenization Data Segment is sent without its Segment Type 123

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019240**<br>**Test case IDs:** TC-019240<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019240** (BR67_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-019240** (BR67_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019240.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019240.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "926135513714653727202181",
      "CardDiscretionaryBlockData": "545713495031082996369366827989050010919199723436029",
      "EncryptedPINBlockData": "01DDF43C6DDFD01102E8B8598D1C57813C7E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "192401",
      "ApprovalNumber": "7N8AKL",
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
      "TokenPANSuffix": "9192",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-019240.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019240.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-019240</td></tr></tbody></table>

</details>

---

## Defect 9: Transaction type not supported for EBT processing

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-019151**<br>**Test case IDs:** TC-019151..TC-019155<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-019151** (BR67_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019152 (BR67_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019153 (BR67_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019154 (BR67_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019155 (BR67_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-019151** (BR67_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for EBT processing  [D-PRG-009]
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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-019151.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019151.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "640473343225535502066944",
      "CardDiscretionaryBlockData": "291667982079765282491394473560650886525745552186352",
      "EncryptedPINBlockData": "957B620E1D7D46F659728E52E4388CC739DB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "191511",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019152</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019151</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019155</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019153</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019154</td></tr></tbody></table>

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

## Defect 12: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-019148**<br>**Test case IDs:** TC-019148, TC-019186, TC-019220, TC-019254<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019148** (BR67_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019186 (BR67_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019220 (BR67_TS3_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019254 (BR67_TS4_TC25) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-019148** (BR67_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019148.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019148.json>))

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
      "SequenceNumber": "191481",
      "ApprovalNumber": "U2RWZR",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-019148.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019148.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-019148, TC-019186, TC-019220, TC-019254</td></tr></tbody></table>

</details>

---

## Defect 13: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019240**<br>**Test case IDs:** TC-019240<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019240** (BR67_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-019240** (BR67_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019240.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019240.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "926135513714653727202181",
      "CardDiscretionaryBlockData": "545713495031082996369366827989050010919199723436029",
      "EncryptedPINBlockData": "01DDF43C6DDFD01102E8B8598D1C57813C7E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "192401",
      "ApprovalNumber": "7N8AKL",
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
      "TokenPANSuffix": "9192",  // ❌ ACTUAL "9192" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `9192` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-019240.json](<../../../Full-run-11_Dec/transactive_ebt_illinois_ebt/test_data/TD-TC-019240.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>9192</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-019240</td></tr></tbody></table>

</details>

---

## Defect 14: Step message label does not match the transaction actually sent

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

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011720Z` · 2026-12-13 01:17 UTC
