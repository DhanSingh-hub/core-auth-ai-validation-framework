# Full-run-11_Dec - southern_alliance_of_states_ebt (BR73 BUYPASS ATL105 Southern Alliance of States EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/southern_alliance_of_states_ebt](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt>) - BR `southern_alliance_of_states_ebt` (BR73 BUYPASS ATL105 Southern Alliance of States EBT, build `full-atl105-df887e6bfd`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-020150**<br>**Test case IDs:** TC-020150..TC-020151, TC-020153..TC-020155, TC-020157..TC-020158, TC-020162..TC-020166, TC-020168..TC-020180, TC-020183, TC-020185..TC-020192, TC-020194..TC-020196, TC-020198..TC-020199, TC-020203..TC-020206, TC-020208..TC-020218, TC-020220..TC-020221, TC-020223..TC-020225, TC-020227..TC-020229, TC-020231..TC-020232, TC-020236..TC-020239, TC-020241..TC-020252, TC-020254..TC-020255, TC-020257..TC-020259, TC-020261..TC-020263, TC-020265..TC-020266, TC-020270..TC-020273, TC-020275..TC-020286, TC-020288..TC-020289, TC-020291..TC-020296, TC-020298..TC-020318, TC-020320..TC-020331<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-020150** (BR73_TS1_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020151 (BR73_TS1_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-020153 (BR73_TS1_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020154 (BR73_TS1_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-020155 (BR73_TS1_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-020157 (BR73_TS1_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020158 (BR73_TS1_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-020162 (BR73_TS1_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020163 (BR73_TS1_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-020164 (BR73_TS1_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-020165 (BR73_TS1_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-020166 (BR73_TS1_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020168 (BR73_TS1_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-020169 (BR73_TS1_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020170 (BR73_TS1_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020171 (BR73_TS1_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020172 (BR73_TS1_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020173 (BR73_TS1_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-020174 (BR73_TS1_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-020175 (BR73_TS1_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020176 (BR73_TS1_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020177 (BR73_TS1_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020178 (BR73_TS1_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020179 (BR73_TS1_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020180 (BR73_TS1_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020183 (BR73_TS1_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020185 (BR73_TS1_TC27) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020186 (BR73_TS1_TC28) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020187 (BR73_TS1_TC29) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020188 (BR73_TS1_TC30) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020189 (BR73_TS1_TC31) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020190 (BR73_TS1_TC32) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020191 (BR73_TS2_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020192 (BR73_TS2_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020194 (BR73_TS2_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020195 (BR73_TS2_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020196 (BR73_TS2_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020198 (BR73_TS2_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020199 (BR73_TS2_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020203 (BR73_TS2_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020204 (BR73_TS2_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020205 (BR73_TS2_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020206 (BR73_TS2_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020208 (BR73_TS2_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020209 (BR73_TS2_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020210 (BR73_TS2_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020211 (BR73_TS2_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020212 (BR73_TS2_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020213 (BR73_TS2_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020214 (BR73_TS2_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020215 (BR73_TS2_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020216 (BR73_TS2_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020217 (BR73_TS2_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020218 (BR73_TS2_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020220 (BR73_TS2_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020221 (BR73_TS2_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020223 (BR73_TS2_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020224 (BR73_TS3_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020225 (BR73_TS3_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020227 (BR73_TS3_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020228 (BR73_TS3_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020229 (BR73_TS3_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020231 (BR73_TS3_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020232 (BR73_TS3_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020236 (BR73_TS3_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020237 (BR73_TS3_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020238 (BR73_TS3_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020239 (BR73_TS3_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020241 (BR73_TS3_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-020242 (BR73_TS3_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020243 (BR73_TS3_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020244 (BR73_TS3_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020245 (BR73_TS3_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020246 (BR73_TS3_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020247 (BR73_TS3_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020248 (BR73_TS3_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020249 (BR73_TS3_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020250 (BR73_TS3_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020251 (BR73_TS3_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020252 (BR73_TS3_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020254 (BR73_TS3_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020255 (BR73_TS3_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020257 (BR73_TS3_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020258 (BR73_TS4_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020259 (BR73_TS4_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020261 (BR73_TS4_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020262 (BR73_TS4_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020263 (BR73_TS4_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020265 (BR73_TS4_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020266 (BR73_TS4_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020270 (BR73_TS4_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020271 (BR73_TS4_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020272 (BR73_TS4_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020273 (BR73_TS4_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020275 (BR73_TS4_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020276 (BR73_TS4_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020277 (BR73_TS4_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020278 (BR73_TS4_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020279 (BR73_TS4_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020280 (BR73_TS4_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020281 (BR73_TS4_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020282 (BR73_TS4_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020283 (BR73_TS4_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020284 (BR73_TS4_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020285 (BR73_TS4_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020286 (BR73_TS4_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020288 (BR73_TS4_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020289 (BR73_TS4_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020291 (BR73_TS4_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020292 (BR73_TS5_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020293 (BR73_TS5_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020294 (BR73_TS5_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020295 (BR73_TS5_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020296 (BR73_TS5_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020298 (BR73_TS6_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020299 (BR73_TS6_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020300 (BR73_TS6_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020301 (BR73_TS6_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020302 (BR73_TS6_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020303 (BR73_TS6_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020304 (BR73_TS7_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020305 (BR73_TS7_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020306 (BR73_TS7_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020307 (BR73_TS7_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020308 (BR73_TS7_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020309 (BR73_TS7_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020310 (BR73_TS8_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020311 (BR73_TS8_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020312 (BR73_TS8_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020313 (BR73_TS8_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020314 (BR73_TS8_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020315 (BR73_TS8_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020316 (BR73_TS9_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020317 (BR73_TS9_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020318 (BR73_TS9_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020320 (BR73_TS10_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020321 (BR73_TS10_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020322 (BR73_TS10_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020323 (BR73_TS10_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020324 (BR73_TS11_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-020325 (BR73_TS11_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020326 (BR73_TS11_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020327 (BR73_TS11_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020328 (BR73_TS12_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-020329 (BR73_TS12_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020330 (BR73_TS12_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020331 (BR73_TS12_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-020150** (BR73_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020150.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020150.json>))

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
      "AccountNumber": "179823701196573739539497",
      "CardDiscretionaryBlockData": "568316509629817565294123098246975001262902162345883",
      "EncryptedPINBlockData": "FC5D7AFACF7DF136E75C6347CEE40C15A9F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201501",
      "ApprovalNumber": "S5Z69P",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-020150.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020150.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-020246 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-020324, TC-020325, TC-020326, TC-020327</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-020244 (step 2), TC-020245 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-020224, TC-020225, TC-020227, TC-020228, TC-020229, TC-020231, TC-020232, TC-020236, TC-020237, TC-020238, TC-020239, TC-020241, TC-020242, TC-020242 (step 2), TC-020243, TC-020243 (step 2), TC-020244, TC-020245, TC-020246, TC-020247, TC-020247 (step 2), TC-020247 (step 3), TC-020248, TC-020248 (step 2), TC-020249, TC-020249 (step 2), TC-020249 (step 3), TC-020249 (step 4), TC-020250, TC-020250 (step 2), TC-020251, TC-020251 (step 2), TC-020252, TC-020254, TC-020255, TC-020257, TC-020304, TC-020305, TC-020306, TC-020306 (step 2), TC-020307, TC-020307 (step 2), TC-020308, TC-020309</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-020174 (step 2), TC-020212 (step 2), TC-020280 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-020316, TC-020317, TC-020318, TC-020320, TC-020321, TC-020322, TC-020323, TC-020328, TC-020329, TC-020330, TC-020331</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-020172 (step 2), TC-020173 (step 2), TC-020210 (step 2), TC-020211 (step 2), TC-020278 (step 2), TC-020279 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-020150, TC-020151, TC-020153, TC-020154, TC-020155, TC-020157, TC-020158, TC-020162, TC-020163, TC-020164, TC-020165, TC-020166, TC-020168, TC-020169, TC-020170, TC-020170 (step 2), TC-020171, TC-020171 (step 2), TC-020172, TC-020173, TC-020174, TC-020175, TC-020175 (step 2), TC-020175 (step 3), TC-020176, TC-020176 (step 2), TC-020177, TC-020177 (step 2), TC-020177 (step 3), TC-020177 (step 4), TC-020178, TC-020178 (step 2), TC-020179, TC-020179 (step 2), TC-020180, TC-020183, TC-020185, TC-020186, TC-020187, TC-020188, TC-020189, TC-020190, TC-020191, TC-020192, TC-020194, TC-020195, TC-020196, TC-020198, TC-020199, TC-020203, TC-020204, TC-020205, TC-020206, TC-020208, TC-020208 (step 2), TC-020209, TC-020209 (step 2), TC-020210, TC-020211, TC-020212, TC-020213, TC-020213 (step 2), TC-020213 (step 3), TC-020214, TC-020214 (step 2), TC-020215, TC-020215 (step 2), TC-020215 (step 3), TC-020215 (step 4), TC-020216, TC-020216 (step 2), TC-020217, TC-020217 (step 2), TC-020218, TC-020220, TC-020221, TC-020223, TC-020258, TC-020259, TC-020261, TC-020262, TC-020263, TC-020265, TC-020266, TC-020270, TC-020271, TC-020272, TC-020273, TC-020275, TC-020276, TC-020276 (step 2), TC-020277, TC-020277 (step 2), TC-020278, TC-020279, TC-020280, TC-020281, TC-020281 (step 2), TC-020281 (step 3), TC-020282, TC-020282 (step 2), TC-020283, TC-020283 (step 2), TC-020283 (step 3), TC-020283 (step 4), TC-020284, TC-020284 (step 2), TC-020285, TC-020285 (step 2), TC-020286, TC-020288, TC-020289, TC-020291, TC-020292, TC-020293, TC-020294, TC-020294 (step 2), TC-020295, TC-020295 (step 2), TC-020296, TC-020298, TC-020299, TC-020300, TC-020300 (step 2), TC-020301, TC-020301 (step 2), TC-020302, TC-020303, TC-020310, TC-020311, TC-020312, TC-020312 (step 2), TC-020313, TC-020313 (step 2), TC-020314, TC-020315</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-020150**<br>**Test case IDs:** TC-020150..TC-020151, TC-020153..TC-020155, TC-020157..TC-020158, TC-020162..TC-020166, TC-020168..TC-020180, TC-020183, TC-020185..TC-020186, TC-020191..TC-020192, TC-020194..TC-020196, TC-020198..TC-020199, TC-020203..TC-020206, TC-020208..TC-020218, TC-020220..TC-020221, TC-020223..TC-020225, TC-020227..TC-020229, TC-020231..TC-020232, TC-020236..TC-020239, TC-020241..TC-020252, TC-020254..TC-020255, TC-020257..TC-020259, TC-020261..TC-020263, TC-020265..TC-020266, TC-020270..TC-020273, TC-020275..TC-020286, TC-020288..TC-020289, TC-020291<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-020150** (BR73_TS1_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020151 (BR73_TS1_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-020153 (BR73_TS1_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020154 (BR73_TS1_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-020155 (BR73_TS1_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-020157 (BR73_TS1_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020158 (BR73_TS1_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-020162 (BR73_TS1_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020163 (BR73_TS1_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-020164 (BR73_TS1_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-020165 (BR73_TS1_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-020166 (BR73_TS1_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020168 (BR73_TS1_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-020169 (BR73_TS1_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020170 (BR73_TS1_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020171 (BR73_TS1_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020172 (BR73_TS1_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020173 (BR73_TS1_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-020174 (BR73_TS1_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-020175 (BR73_TS1_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020176 (BR73_TS1_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020177 (BR73_TS1_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020178 (BR73_TS1_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020179 (BR73_TS1_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020180 (BR73_TS1_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020183 (BR73_TS1_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020185 (BR73_TS1_TC27) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020186 (BR73_TS1_TC28) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020191 (BR73_TS2_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020192 (BR73_TS2_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020194 (BR73_TS2_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020195 (BR73_TS2_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020196 (BR73_TS2_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020198 (BR73_TS2_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020199 (BR73_TS2_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020203 (BR73_TS2_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020204 (BR73_TS2_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020205 (BR73_TS2_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020206 (BR73_TS2_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020208 (BR73_TS2_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020209 (BR73_TS2_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020210 (BR73_TS2_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020211 (BR73_TS2_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020212 (BR73_TS2_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020213 (BR73_TS2_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020214 (BR73_TS2_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020215 (BR73_TS2_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020216 (BR73_TS2_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020217 (BR73_TS2_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020218 (BR73_TS2_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020220 (BR73_TS2_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020221 (BR73_TS2_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020223 (BR73_TS2_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020224 (BR73_TS3_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020225 (BR73_TS3_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020227 (BR73_TS3_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020228 (BR73_TS3_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020229 (BR73_TS3_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020231 (BR73_TS3_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020232 (BR73_TS3_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020236 (BR73_TS3_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020237 (BR73_TS3_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020238 (BR73_TS3_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020239 (BR73_TS3_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020241 (BR73_TS3_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-020242 (BR73_TS3_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020243 (BR73_TS3_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020244 (BR73_TS3_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020245 (BR73_TS3_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020246 (BR73_TS3_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020247 (BR73_TS3_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020248 (BR73_TS3_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020249 (BR73_TS3_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020250 (BR73_TS3_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020251 (BR73_TS3_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020252 (BR73_TS3_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020254 (BR73_TS3_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020255 (BR73_TS3_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020257 (BR73_TS3_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020258 (BR73_TS4_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020259 (BR73_TS4_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020261 (BR73_TS4_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020262 (BR73_TS4_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020263 (BR73_TS4_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020265 (BR73_TS4_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020266 (BR73_TS4_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020270 (BR73_TS4_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020271 (BR73_TS4_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020272 (BR73_TS4_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020273 (BR73_TS4_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020275 (BR73_TS4_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020276 (BR73_TS4_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020277 (BR73_TS4_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020278 (BR73_TS4_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020279 (BR73_TS4_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020280 (BR73_TS4_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020281 (BR73_TS4_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020282 (BR73_TS4_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020283 (BR73_TS4_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020284 (BR73_TS4_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020285 (BR73_TS4_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020286 (BR73_TS4_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020288 (BR73_TS4_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020289 (BR73_TS4_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020291 (BR73_TS4_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-020150** (BR73_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020150.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020150.json>))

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
      "AccountNumber": "179823701196573739539497",
      "CardDiscretionaryBlockData": "568316509629817565294123098246975001262902162345883",
      "EncryptedPINBlockData": "FC5D7AFACF7DF136E75C6347CEE40C15A9F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201501",
      "ApprovalNumber": "S5Z69P",  // ❌ ACTUAL "S5Z69P" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `S5Z69P` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-020150.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020150.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0GFLLG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020216</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>17561D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020170</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3C8BAS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020248</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3D6GRU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020208</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3QTLQY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020250</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5B8RBL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020172</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5BG4Q4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020213 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5CHU9G</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-020258, TC-020259, TC-020261, TC-020262, TC-020263, TC-020265, TC-020266, TC-020270, TC-020271, TC-020272, TC-020273, TC-020275, TC-020288, TC-020289, TC-020291</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5YBW4G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020213</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>61VFUX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020243</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6X8YCI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020215</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8AD83Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020246</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8RKKAV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020242</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>96562C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020276</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ABKTAC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020282</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AIA7CB</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-020191, TC-020192, TC-020194, TC-020195, TC-020196, TC-020198, TC-020199, TC-020203, TC-020204, TC-020205, TC-020206, TC-020220, TC-020221, TC-020223</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AKZTWX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020210</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BQ6WP5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020286</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DHFBKG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020245</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DNZ32C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020247</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DPEOXJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020173</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DQ5UWC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020178</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E3V6EP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020171</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EMEVZS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020247 (step 3)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F68AO2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020218</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G0CZXK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020217</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G8TRFU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020279</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GLDRYK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020211</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HOL58N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020175</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IR0R2X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020280</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LQ8H0R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020212</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NBG7S7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020174</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O8ASIL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020278</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OY998K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020214</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R8CRXI</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-020224, TC-020225, TC-020227, TC-020228, TC-020229, TC-020231, TC-020232, TC-020236, TC-020237, TC-020238, TC-020239, TC-020241, TC-020254, TC-020255, TC-020257</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RA3F80</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020179</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RTH788</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020252</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S5Z69P</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-020150, TC-020151, TC-020153, TC-020154, TC-020155, TC-020157, TC-020158, TC-020162, TC-020163, TC-020164, TC-020165, TC-020166, TC-020168, TC-020169, TC-020183, TC-020185, TC-020186</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>THYW5P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020249</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U7UI8A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020284</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>US35N2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020209</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>US5RCL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020283</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VBRNTA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020175 (step 3)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W30K38</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020251</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W3EAYZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020244</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WHZWJ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020176</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XBTIDL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020180</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y3KWTL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020281</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y7A0U3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020177</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YIX8VD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020281 (step 3)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YP93C7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020277</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZP9PYZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020285</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-020150**<br>**Test case IDs:** TC-020150..TC-020151, TC-020153..TC-020155, TC-020157..TC-020158, TC-020162..TC-020166, TC-020168..TC-020180, TC-020183, TC-020185..TC-020192, TC-020194..TC-020196, TC-020198..TC-020199, TC-020203..TC-020206, TC-020208..TC-020218, TC-020220..TC-020221, TC-020223, TC-020292..TC-020296, TC-020298..TC-020303, TC-020316..TC-020318, TC-020320..TC-020323<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-020150** (BR73_TS1_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020151 (BR73_TS1_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-020153 (BR73_TS1_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020154 (BR73_TS1_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-020155 (BR73_TS1_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-020157 (BR73_TS1_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020158 (BR73_TS1_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-020162 (BR73_TS1_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020163 (BR73_TS1_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-020164 (BR73_TS1_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-020165 (BR73_TS1_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-020166 (BR73_TS1_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020168 (BR73_TS1_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-020169 (BR73_TS1_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020170 (BR73_TS1_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020171 (BR73_TS1_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020172 (BR73_TS1_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020173 (BR73_TS1_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-020174 (BR73_TS1_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-020175 (BR73_TS1_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020176 (BR73_TS1_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020177 (BR73_TS1_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020178 (BR73_TS1_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020179 (BR73_TS1_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020180 (BR73_TS1_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020183 (BR73_TS1_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020185 (BR73_TS1_TC27) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020186 (BR73_TS1_TC28) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020187 (BR73_TS1_TC29) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020188 (BR73_TS1_TC30) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020189 (BR73_TS1_TC31) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020190 (BR73_TS1_TC32) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020191 (BR73_TS2_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020192 (BR73_TS2_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020194 (BR73_TS2_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020195 (BR73_TS2_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020196 (BR73_TS2_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020198 (BR73_TS2_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020199 (BR73_TS2_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020203 (BR73_TS2_TC8) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020204 (BR73_TS2_TC9) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020205 (BR73_TS2_TC10) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020206 (BR73_TS2_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020208 (BR73_TS2_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020209 (BR73_TS2_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020210 (BR73_TS2_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020211 (BR73_TS2_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020212 (BR73_TS2_TC16) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020213 (BR73_TS2_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020214 (BR73_TS2_TC18) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020215 (BR73_TS2_TC19) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020216 (BR73_TS2_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020217 (BR73_TS2_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020218 (BR73_TS2_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020220 (BR73_TS2_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020221 (BR73_TS2_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020223 (BR73_TS2_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020292 (BR73_TS5_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020293 (BR73_TS5_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020294 (BR73_TS5_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020295 (BR73_TS5_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020296 (BR73_TS5_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020298 (BR73_TS6_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020299 (BR73_TS6_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020300 (BR73_TS6_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020301 (BR73_TS6_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020302 (BR73_TS6_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020303 (BR73_TS6_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020316 (BR73_TS9_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020317 (BR73_TS9_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020318 (BR73_TS9_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020320 (BR73_TS10_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020321 (BR73_TS10_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020322 (BR73_TS10_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020323 (BR73_TS10_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-020150** (BR73_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020150.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020150.json>))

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
      "AccountNumber": "179823701196573739539497",
      "CardDiscretionaryBlockData": "568316509629817565294123098246975001262902162345883",  // ❌ ACTUAL "568316509629817565294123098246975001262902162345883" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "FC5D7AFACF7DF136E75C6347CEE40C15A9F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201501",
      "ApprovalNumber": "S5Z69P",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `568316509629817565294123098246975001262902162345883` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-020150.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020150.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>023527643914081840868448214536520985531354240197468</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020216, TC-020216 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>063836792231762041033749579684459007494928941725176</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020212</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>067755795771547881025289095742563204197778001563312</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020190</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>131899016967269173455384720364731785967717005366942</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020175, TC-020175 (step 2), TC-020175 (step 3)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>131915938842996511702123112228643907911565275907605</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020151</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>198625344280373149843842858790609357369701499179473</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020321</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>279756645217636032038067187219442678219235240235129</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020171, TC-020171 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>332334675597629079875308595156242015542246650666915</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020322</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>332683815678195550423154344609610735541826085817602</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020174</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>351319002628714745347643604588499905966827370893598</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020217, TC-020217 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>389711793666135267094298643252723099132051528079342</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020179, TC-020179 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>431928261925634270061290775624031057203097015459959</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020174 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>451879750239598020285684108266794940935603689374482</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-020191, TC-020194, TC-020195, TC-020196, TC-020198, TC-020199, TC-020203, TC-020204, TC-020205, TC-020220, TC-020221, TC-020223</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>452041346042668605128993120267268631245069091766635</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020302</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>458150750905250095949105737259482481740284447183511</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020292</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>460663676212106625024394560526346108635929950208886</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-020215, TC-020215 (step 2), TC-020215 (step 3), TC-020215 (step 4)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>462414818040109900695776277243290180664321545071712</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020192</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>465950402478121501448014435616933557230805307287649</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020178, TC-020178 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>544417090212128888957252827273734119201570886051968</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020166</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>551771774915295457339704390073283876963402815104312</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020176, TC-020176 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>558602166554787356744173519913228445944540028623513</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020295, TC-020295 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>559626711407993029365259944051409819672931394766665</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020294, TC-020294 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>568316509629817565294123098246975001262902162345883</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-020150, TC-020153, TC-020154, TC-020155, TC-020157, TC-020158, TC-020162, TC-020163, TC-020164, TC-020165, TC-020168, TC-020169, TC-020183, TC-020185</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>570288134595098388866929010509526585988659238604661</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-020177, TC-020177 (step 2), TC-020177 (step 3), TC-020177 (step 4)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>572024264424749065097798916132772765704074107163257</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020209, TC-020209 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>574448921489933738039024573104841006420654472932262</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020213, TC-020213 (step 2), TC-020213 (step 3)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>599216358496948999438212413919656109744976277660119</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020187</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>605320497617806093708184483426873954641937257992328</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020206</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>647845146804321779183122617858122010187704151485730</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020316</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>656518237795902700677172774116311436440581034077662</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020172, TC-020172 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>663353909132194930576416799384395245748900475062278</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020186</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>677430765945834205832042893986036605715099654127338</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020211, TC-020211 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>714110269335243637441959889471018090577396110113123</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020218</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>729435857627465269795291794199465128772373433460744</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020188</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>747495402616156379085005735170980227669739388699162</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020298, TC-020303</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>766224621674907907079993257733907789853675039918709</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020214, TC-020214 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>777206739178860327296828054520706997828024001116208</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020301, TC-020301 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807348963200591101679762398439092603288619500091690</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020318</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>835717076000796594829343748061891174236699644033092</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020170, TC-020170 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>837072906698865011600355281717107302920410875721332</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020208, TC-020208 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>839611679034927330174374293534093969103545495088274</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020320, TC-020323</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>859928225053413537108699699589079548972711820324433</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020173, TC-020173 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>897370242791736611766261252695817181597960399391714</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020317</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>898973397915014505232065167363266816958950696619314</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020296</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>914181758303968523401485320388064077310453424759709</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020210, TC-020210 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>916872013748886925616816889566272501860086900114218</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020293</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>919985539658183740750282533457789723475183095661945</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020180</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>936961038699703890481153105863816836036208144361407</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020189</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>957857117931552849859282486581643800431521460911228</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020299</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>960239378899929439951790638282013227167093505958916</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020300, TC-020300 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>960261300455117756678410306153844289602683275633442</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020212 (step 2)</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-020178**<br>**Test case IDs:** TC-020178..TC-020180, TC-020216..TC-020218, TC-020250..TC-020252, TC-020284..TC-020286, TC-020295..TC-020296, TC-020301..TC-020302, TC-020307..TC-020308, TC-020313..TC-020314, TC-020318, TC-020322, TC-020326, TC-020330<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-020178** (BR73_TS1_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020179 (BR73_TS1_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020180 (BR73_TS1_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020216 (BR73_TS2_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020217 (BR73_TS2_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020218 (BR73_TS2_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020250 (BR73_TS3_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020251 (BR73_TS3_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020252 (BR73_TS3_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020284 (BR73_TS4_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020285 (BR73_TS4_TC22) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020286 (BR73_TS4_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020295 (BR73_TS5_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020296 (BR73_TS5_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020301 (BR73_TS6_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020302 (BR73_TS6_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020307 (BR73_TS7_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020308 (BR73_TS7_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020313 (BR73_TS8_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020314 (BR73_TS8_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020318 (BR73_TS9_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020322 (BR73_TS10_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020326 (BR73_TS11_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020330 (BR73_TS12_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-020178** (BR73_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020178.step1.purchase.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020178.step1.purchase.json>))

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
      "AccountNumber": "014075144820556846013045",
      "CardDiscretionaryBlockData": "465950402478121501448014435616933557230805307287649",
      "EncryptedPINBlockData": "4851A8F5CE096F05ED7662DDB9DEC9CAA0B8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201781",
      "ApprovalNumber": "DQ5UWC",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-020178.step2.reversal.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020178.step2.reversal.json>))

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
      "AccountNumber": "014075144820556846013045",
      "CardDiscretionaryBlockData": "465950402478121501448014435616933557230805307287649",
      "EncryptedPINBlockData": "B14F9CF631280223AA4A01A85990BEE99FB4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201781",
      "ApprovalNumber": "0NBRVE",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-020178.step3.totals.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020178.step3.totals.json>))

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
      "HardwareVersion": "5DGWLJA5",
      "SoftwareVersion": "WC5FIAG7",
      "FirmwareVersion": "WGJRND9H",
      "SequenceNumber": "201782",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-020178.step3.totals.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020178.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-020178 (step 3), TC-020179 (step 3), TC-020180 (step 2), TC-020216 (step 3), TC-020217 (step 3), TC-020218 (step 2), TC-020250 (step 3), TC-020251 (step 3), TC-020252 (step 2), TC-020284 (step 3), TC-020285 (step 3), TC-020286 (step 2), TC-020295 (step 3), TC-020296 (step 2), TC-020301 (step 3), TC-020302 (step 2), TC-020307 (step 3), TC-020308 (step 2), TC-020313 (step 3), TC-020314 (step 2), TC-020318 (step 2), TC-020322 (step 2), TC-020326 (step 2), TC-020330 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020166**<br>**Test case IDs:** TC-020166, TC-020206, TC-020239, TC-020273<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020166** (BR73_TS1_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020206 (BR73_TS2_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020239 (BR73_TS3_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020273 (BR73_TS4_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-020166** (BR73_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020166.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020166.json>))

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
      "AccountNumber": "501930489312558340251259",
      "CardDiscretionaryBlockData": "544417090212128888957252827273734119201570886051968",
      "EncryptedPINBlockData": "A9E16F6A1F5CF9DB09CD92DE9E9BBE75B052",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201661",
      "ApprovalNumber": "S5Z69P",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "9578364865",
      "WICDiscountAmount": "0000000000000000000000000000000068366557",  // ❌ ACTUAL "0000000000000000000000000000000068366557" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "SYIGXDLZMN60ID0F8SNAYCDTR9EJKDU5M5BXGKC9LSJ8M8FP9CMOIO9X77M1WQOCSPC37UHZE4TLOJ3O8DQ67YPAAEWX2TZOIOXQVPP4N2SOT2641A8S0WELFXJWLY0561TAE4EM8M48VNB8J1SX9IW0EBZ887HNFPE1XD3KVCYWP759TSXXOBX0TD1FTCZ6LW3AF5N5N63LFA6N9I63Q8BY0EWJ71YFSB8C36R5DJB7DQUFWEJQCRDKA7BX24DYH4S6S12CVIZICQYK3GOGB1BPDHZ97QCVBFRV8GVFYA4N70XLAG35IP4K57FW17C8QS3D8L95U8UAIYLK276P7SGYVDI6XAXY8P6ZIWEDAP9RUAZHONV5F3P18F2LLZS50UBAOEEZK7TDIP1K7NQOAXWLH7XJ4AJHSFQVKM4LCHMD32FAJZNXQAV6JLEJL46XNZ2FHIUUB871JTLOF9XF9DJC69B0Y9DAWB52LMNP9MLEA7OZBG6BBHSDRJU3GUOC0TFSL921SX5IPWPRZF9NG9R3PVSO22A2PZ10O1WKXLG6S9MREF5UXI4HHSKNEBQHTZXQY4GL94I491PKF9J04QL26UEJ0GD6ZU9KBZVV6ZM5YFQXFE3N1NMVHT54J47UIO58KCQ51EP3XSM68JSVXDDUDNPMP7386PU1VIEX1V0S511EY3V3QXE93O3MIOI978F97SZLXYTB4YRUM63WBNV4YLK0SKEF3LPVUG21I7V84DA7RSHWNMMTPCMG42HJQJBJXFGZXFVE1YXXWY020O7LJYS0HBGXE00H31V3G8401B7PP357OLNYYXCRI7A2LHGGIJZOE7C3IQNZDDTGLIF7BF31GE1EP2L99I9TTCERNY75THJ98Z3UZKF1A6ILHC9XKJD39PWBBUGK4G7C3859E30LOCBH9KY284M250ZBNPG10M4L2LM00UDPOLGTMMFRMXSC5LMXCIX4S3RM4VB78O0GJGGHANCOUM006IKNGTB3N2K7I6RI7PT8JTSWJDJ6VSW8A17VCBTHYHA5TPCXTUQOACNVTF9VOXGCWJ67X3HDYFMBUJ1PNLK41983Y0OO0AVW3WZ3ONPWOD9AQHVKX504FB84MRZTAY3NGGT3GG534Q2H6TAFYXFZIBLV9FCNNE2U07NNMF4LMEVFWDKSUFXHYIXLTNMQN9E2OLVOOJQYNCUKH66RU7OZPQG5R5RPHGDWY60NHNELFAD6QDEVWC6Y07D32QX6WIADN4H3RQHEYCK29MARSDMFXJQKZ4Q3LJCBACAKA30OSA9II36E5WB7WZGYCR2BLR8F9BKZLL8ZHCQ3R8A5MGCIVX6BPPB3M4F6RTG0VDTIHAGTTVJOW9FVW6PH02IUUI11TCSZ3UCE177JXBLO14BQIVHBHDLFRM523D87GBVS7Y7FQ2Q4AONL0LZ0CNVEP2L9XF4LQ53UQTDO61DQ3MJZZJ4OND1A7ZDNCBAK4WMJ39XRZJI8CSCBZC07YJMDAQQERIJ9HFC68E8QH7INHBYDADEZRPRUSSDCMWO6NGOSVQLA5JH3654TFZX8TR19NZGOJ8L2VL3RMZ3JVW27TE7YB12B63FJHKEH7KXLBMVJBFTVA5WAM7T79C5DT2KBD3JMKTRKDRXUB0H4LEW8VS126SBAN0AF9C2VH5KBUDDG0HUUN971IUO9L2RLFNFVK26QX0QAN7RO5QK8V2YKBKNBSY6OAW30OZT747UE3T4O2251BZ9JBLRWWPVR2KSCQVSDG02XZFPG44Y4UHV0AYRTZVRCXB7LLWWRI2ZCOAUVC9R5GM3WC621NP7OXHO23E0K54XD01D1PZURG5J2B06E136MNUD7GGZ2Q5NG4N8BSA0ZJ803O444S7FI3XYJWMI10FV6JO6LCBLECAZS7GW5MHKK9SHT2YXW17K8CU0E43OWIXKST0COTZ3XJCD3K056ENG17KMO49O34TEV1XH6DDN6FUWLB0XFDXAUV5ELQ6JXT9BA2O4WVSGR3FHPUTGXXPMO6QFCSBE4A3WOIYK1QB5N9NZPCZQ7TQLQDHENOMSTABSGGB3LJ2FB2HH8UIO64WG0C7975R4E2JFWLJMFW9Y34OOEP7Y65HP3LIWL1SQJ3V5RZM6HWCLEN95PC754T12FAJ7WO7OLZ0JAFAZNY559KQ2A7W29B7Y152BALY3K2SEY7GZZ5F8RHFFSOPCRFXE2Q3C0IDEFS8IV6CC2Z370BVLJNOS3FE5AA60GIRN3316UCX6107ZBBCENGSMX70HME6Y03J0MTRM87VPIFQOMNJ8AHPH1Y9P3Q8WR1LW74J4DEWN3T3UQI1076I4XAWVJK18H3JE94W8RVVVP5D66ZY1MX57YHX2QDPLRDKS57I92S77Z4IKXF668UYUDKCETOJAQCSTZJP1R6YMMW3ZDTFWEUFEI03D8O76Q7IBRFCYIWAFC94FTKZOH19SB0IEUYNGJ4PLCSPX69TSAI22KE2P119I3X52CPK61Q55Z9ZSOC69ZRFVTRU1NABVNKNKIFZAI6CLAY089HXAZPGCWXVXCWDZ8B69ZEZUU5VXJHDB3W6QMW6P1L8TDFKVK276HI78CMW59V2RAD5UE8KPCRT7Z5C8HS1YASMYQ4RKDRSRMFYDEDRLHCCDP24TMID0LUY83XEH4BYWYB3NJ6J6MSW6BU6OFXSAZEFCU03UUHDPD8R4122GA7K77V9U9JKR36NBDX6W5BM1EGUSHXHA2WT8UVKLPHFN8XDU7WGUNZVBFKML3M7H5SHB160VYUR63XVYPOXWXU67A76SU8D19GHDRXZJF4Y8UWTSOPXDZROG1W8S920L229NHQUZM3SKUQCCE2LZSO8MLVSOFLBOZHQSFWS9A5TWFMV9YW0RED2BDTC2AX8MRQZRXVGCAVEXCHBM5BL6DO2XYJAQZPFUYXH80XX2QGA7WC1QDK1RK273TD5HXKD3XE2GBYOBC8AJ0W96FDTFQBEIWH",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000068366557` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-020166.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020166.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000068366557</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020166</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000068631174</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020206</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000082679273</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020239</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000089852784</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020273</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020166**<br>**Test case IDs:** TC-020166, TC-020206, TC-020239, TC-020273<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020166** (BR73_TS1_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020206 (BR73_TS2_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020239 (BR73_TS3_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020273 (BR73_TS4_TC11) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-020166** (BR73_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020166.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020166.json>))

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
      "AccountNumber": "501930489312558340251259",
      "CardDiscretionaryBlockData": "544417090212128888957252827273734119201570886051968",
      "EncryptedPINBlockData": "A9E16F6A1F5CF9DB09CD92DE9E9BBE75B052",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201661",
      "ApprovalNumber": "S5Z69P",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "9578364865",
      "WICDiscountAmount": "0000000000000000000000000000000068366557",
      "WICProductData": "SYIGXDLZMN60ID0F8SNAYCDTR9EJKDU5M5BXGKC9LSJ8M8FP9CMOIO9X77M1WQOCSPC37UHZE4TLOJ3O8DQ67YPAAEWX2TZOIOXQVPP4N2SOT2641A8S0WELFXJWLY0561TAE4EM8M48VNB8J1SX9IW0EBZ887HNFPE1XD3KVCYWP759TSXXOBX0TD1FTCZ6LW3AF5N5N63LFA6N9I63Q8BY0EWJ71YFSB8C36R5DJB7DQUFWEJQCRDKA7BX24DYH4S6S12CVIZICQYK3GOGB1BPDHZ97QCVBFRV8GVFYA4N70XLAG35IP4K57FW17C8QS3D8L95U8UAIYLK276P7SGYVDI6XAXY8P6ZIWEDAP9RUAZHONV5F3P18F2LLZS50UBAOEEZK7TDIP1K7NQOAXWLH7XJ4AJHSFQVKM4LCHMD32FAJZNXQAV6JLEJL46XNZ2FHIUUB871JTLOF9XF9DJC69B0Y9DAWB52LMNP9MLEA7OZBG6BBHSDRJU3GUOC0TFSL921SX5IPWPRZF9NG9R3PVSO22A2PZ10O1WKXLG6S9MREF5UXI4HHSKNEBQHTZXQY4GL94I491PKF9J04QL26UEJ0GD6ZU9KBZVV6ZM5YFQXFE3N1NMVHT54J47UIO58KCQ51EP3XSM68JSVXDDUDNPMP7386PU1VIEX1V0S511EY3V3QXE93O3MIOI978F97SZLXYTB4YRUM63WBNV4YLK0SKEF3LPVUG21I7V84DA7RSHWNMMTPCMG42HJQJBJXFGZXFVE1YXXWY020O7LJYS0HBGXE00H31V3G8401B7PP357OLNYYXCRI7A2LHGGIJZOE7C3IQNZDDTGLIF7BF31GE1EP2L99I9TTCERNY75THJ98Z3UZKF1A6ILHC9XKJD39PWBBUGK4G7C3859E30LOCBH9KY284M250ZBNPG10M4L2LM00UDPOLGTMMFRMXSC5LMXCIX4S3RM4VB78O0GJGGHANCOUM006IKNGTB3N2K7I6RI7PT8JTSWJDJ6VSW8A17VCBTHYHA5TPCXTUQOACNVTF9VOXGCWJ67X3HDYFMBUJ1PNLK41983Y0OO0AVW3WZ3ONPWOD9AQHVKX504FB84MRZTAY3NGGT3GG534Q2H6TAFYXFZIBLV9FCNNE2U07NNMF4LMEVFWDKSUFXHYIXLTNMQN9E2OLVOOJQYNCUKH66RU7OZPQG5R5RPHGDWY60NHNELFAD6QDEVWC6Y07D32QX6WIADN4H3RQHEYCK29MARSDMFXJQKZ4Q3LJCBACAKA30OSA9II36E5WB7WZGYCR2BLR8F9BKZLL8ZHCQ3R8A5MGCIVX6BPPB3M4F6RTG0VDTIHAGTTVJOW9FVW6PH02IUUI11TCSZ3UCE177JXBLO14BQIVHBHDLFRM523D87GBVS7Y7FQ2Q4AONL0LZ0CNVEP2L9XF4LQ53UQTDO61DQ3MJZZJ4OND1A7ZDNCBAK4WMJ39XRZJI8CSCBZC07YJMDAQQERIJ9HFC68E8QH7INHBYDADEZRPRUSSDCMWO6NGOSVQLA5JH3654TFZX8TR19NZGOJ8L2VL3RMZ3JVW27TE7YB12B63FJHKEH7KXLBMVJBFTVA5WAM7T79C5DT2KBD3JMKTRKDRXUB0H4LEW8VS126SBAN0AF9C2VH5KBUDDG0HUUN971IUO9L2RLFNFVK26QX0QAN7RO5QK8V2YKBKNBSY6OAW30OZT747UE3T4O2251BZ9JBLRWWPVR2KSCQVSDG02XZFPG44Y4UHV0AYRTZVRCXB7LLWWRI2ZCOAUVC9R5GM3WC621NP7OXHO23E0K54XD01D1PZURG5J2B06E136MNUD7GGZ2Q5NG4N8BSA0ZJ803O444S7FI3XYJWMI10FV6JO6LCBLECAZS7GW5MHKK9SHT2YXW17K8CU0E43OWIXKST0COTZ3XJCD3K056ENG17KMO49O34TEV1XH6DDN6FUWLB0XFDXAUV5ELQ6JXT9BA2O4WVSGR3FHPUTGXXPMO6QFCSBE4A3WOIYK1QB5N9NZPCZQ7TQLQDHENOMSTABSGGB3LJ2FB2HH8UIO64WG0C7975R4E2JFWLJMFW9Y34OOEP7Y65HP3LIWL1SQJ3V5RZM6HWCLEN95PC754T12FAJ7WO7OLZ0JAFAZNY559KQ2A7W29B7Y152BALY3K2SEY7GZZ5F8RHFFSOPCRFXE2Q3C0IDEFS8IV6CC2Z370BVLJNOS3FE5AA60GIRN3316UCX6107ZBBCENGSMX70HME6Y03J0MTRM87VPIFQOMNJ8AHPH1Y9P3Q8WR1LW74J4DEWN3T3UQI1076I4XAWVJK18H3JE94W8RVVVP5D66ZY1MX57YHX2QDPLRDKS57I92S77Z4IKXF668UYUDKCETOJAQCSTZJP1R6YMMW3ZDTFWEUFEI03D8O76Q7IBRFCYIWAFC94FTKZOH19SB0IEUYNGJ4PLCSPX69TSAI22KE2P119I3X52CPK61Q55Z9ZSOC69ZRFVTRU1NABVNKNKIFZAI6CLAY089HXAZPGCWXVXCWDZ8B69ZEZUU5VXJHDB3W6QMW6P1L8TDFKVK276HI78CMW59V2RAD5UE8KPCRT7Z5C8HS1YASMYQ4RKDRSRMFYDEDRLHCCDP24TMID0LUY83XEH4BYWYB3NJ6J6MSW6BU6OFXSAZEFCU03UUHDPD8R4122GA7K77V9U9JKR36NBDX6W5BM1EGUSHXHA2WT8UVKLPHFN8XDU7WGUNZVBFKML3M7H5SHB160VYUR63XVYPOXWXU67A76SU8D19GHDRXZJF4Y8UWTSOPXDZROG1W8S920L229NHQUZM3SKUQCCE2LZSO8MLVSOFLBOZHQSFWS9A5TWFMV9YW0RED2BDTC2AX8MRQZRXVGCAVEXCHBM5BL6DO2XYJAQZPFUYXH80XX2QGA7WC1QDK1RK273TD5HXKD3XE2GBYOBC8AJ0W96FDTFQBEIWH",  // ❌ ACTUAL "SYIGXDLZMN60ID0F8SNAYCDTR9EJKDU5M5BXGKC9LSJ8M8FP9CMOIO9X77M1WQOCSPC37UHZE4TLOJ3O8DQ67YPAAEWX2TZOIOXQVPP4N2SOT2641A8S0WELFXJWLY0561TAE4EM8M48VNB8J1SX9IW0EBZ887HNFPE1XD3KVCYWP759TSXXOBX0TD1FTCZ6LW3AF5N5N63LFA6N9I63Q8BY0EWJ71YFSB8C36R5DJB7DQUFWEJQCRDKA7BX24DYH4S6S12CVIZICQYK3GOGB1BPDHZ97QCVBFRV8GVFYA4N70XLAG35IP4K57FW17C8QS3D8L95U8UAIYLK276P7SGYVDI6XAXY8P6ZIWEDAP9RUAZHONV5F3P18F2LLZS50UBAOEEZK7TDIP1K7NQOAXWLH7XJ4AJHSFQVKM4LCHMD32FAJZNXQAV6JLEJL46XNZ2FHIUUB871JTLOF9XF9DJC69B0Y9DAWB52LMNP9MLEA7OZBG6BBHSDRJU3GUOC0TFSL921SX5IPWPRZF9NG9R3PVSO22A2PZ10O1WKXLG6S9MREF5UXI4HHSKNEBQHTZXQY4GL94I491PKF9J04QL26UEJ0GD6ZU9KBZVV6ZM5YFQXFE3N1NMVHT54J47UIO58KCQ51EP3XSM68JSVXDDUDNPMP7386PU1VIEX1V0S511EY3V3QXE93O3MIOI978F97SZLXYTB4YRUM63WBNV4YLK0SKEF3LPVUG21I7V84DA7RSHWNMMTPCMG42HJQJBJXFGZXFVE1YXXWY020O7LJYS0HBGXE00H31V3G8401B7PP357OLNYYXCRI7A2LHGGIJZOE7C3IQNZDDTGLIF7BF31GE1EP2L99I9TTCERNY75THJ98Z3UZKF1A6ILHC9XKJD39PWBBUGK4G7C3859E30LOCBH9KY284M250ZBNPG10M4L2LM00UDPOLGTMMFRMXSC5LMXCIX4S3RM4VB78O0GJGGHANCOUM006IKNGTB3N2K7I6RI7PT8JTSWJDJ6VSW8A17VCBTHYHA5TPCXTUQOACNVTF9VOXGCWJ67X3HDYFMBUJ1PNLK41983Y0OO0AVW3WZ3ONPWOD9AQHVKX504FB84MRZTAY3NGGT3GG534Q2H6TAFYXFZIBLV9FCNNE2U07NNMF4LMEVFWDKSUFXHYIXLTNMQN9E2OLVOOJQYNCUKH66RU7OZPQG5R5RPHGDWY60NHNELFAD6QDEVWC6Y07D32QX6WIADN4H3RQHEYCK29MARSDMFXJQKZ4Q3LJCBACAKA30OSA9II36E5WB7WZGYCR2BLR8F9BKZLL8ZHCQ3R8A5MGCIVX6BPPB3M4F6RTG0VDTIHAGTTVJOW9FVW6PH02IUUI11TCSZ3UCE177JXBLO14BQIVHBHDLFRM523D87GBVS7Y7FQ2Q4AONL0LZ0CNVEP2L9XF4LQ53UQTDO61DQ3MJZZJ4OND1A7ZDNCBAK4WMJ39XRZJI8CSCBZC07YJMDAQQERIJ9HFC68E8QH7INHBYDADEZRPRUSSDCMWO6NGOSVQLA5JH3654TFZX8TR19NZGOJ8L2VL3RMZ3JVW27TE7YB12B63FJHKEH7KXLBMVJBFTVA5WAM7T79C5DT2KBD3JMKTRKDRXUB0H4LEW8VS126SBAN0AF9C2VH5KBUDDG0HUUN971IUO9L2RLFNFVK26QX0QAN7RO5QK8V2YKBKNBSY6OAW30OZT747UE3T4O2251BZ9JBLRWWPVR2KSCQVSDG02XZFPG44Y4UHV0AYRTZVRCXB7LLWWRI2ZCOAUVC9R5GM3WC621NP7OXHO23E0K54XD01D1PZURG5J2B06E136MNUD7GGZ2Q5NG4N8BSA0ZJ803O444S7FI3XYJWMI10FV6JO6LCBLECAZS7GW5MHKK9SHT2YXW17K8CU0E43OWIXKST0COTZ3XJCD3K056ENG17KMO49O34TEV1XH6DDN6FUWLB0XFDXAUV5ELQ6JXT9BA2O4WVSGR3FHPUTGXXPMO6QFCSBE4A3WOIYK1QB5N9NZPCZQ7TQLQDHENOMSTABSGGB3LJ2FB2HH8UIO64WG0C7975R4E2JFWLJMFW9Y34OOEP7Y65HP3LIWL1SQJ3V5RZM6HWCLEN95PC754T12FAJ7WO7OLZ0JAFAZNY559KQ2A7W29B7Y152BALY3K2SEY7GZZ5F8RHFFSOPCRFXE2Q3C0IDEFS8IV6CC2Z370BVLJNOS3FE5AA60GIRN3316UCX6107ZBBCENGSMX70HME6Y03J0MTRM87VPIFQOMNJ8AHPH1Y9P3Q8WR1LW74J4DEWN3T3UQI1076I4XAWVJK18H3JE94W8RVVVP5D66ZY1MX57YHX2QDPLRDKS57I92S77Z4IKXF668UYUDKCETOJAQCSTZJP1R6YMMW3ZDTFWEUFEI03D8O76Q7IBRFCYIWAFC94FTKZOH19SB0IEUYNGJ4PLCSPX69TSAI22KE2P119I3X52CPK61Q55Z9ZSOC69ZRFVTRU1NABVNKNKIFZAI6CLAY089HXAZPGCWXVXCWDZ8B69ZEZUU5VXJHDB3W6QMW6P1L8TDFKVK276HI78CMW59V2RAD5UE8KPCRT7Z5C8HS1YASMYQ4RKDRSRMFYDEDRLHCCDP24TMID0LUY83XEH4BYWYB3NJ6J6MSW6BU6OFXSAZEFCU03UUHDPD8R4122GA7K77V9U9JKR36NBDX6W5BM1EGUSHXHA2WT8UVKLPHFN8XDU7WGUNZVBFKML3M7H5SHB160VYUR63XVYPOXWXU67A76SU8D19GHDRXZJF4Y8UWTSOPXDZROG1W8S920L229NHQUZM3SKUQCCE2LZSO8MLVSOFLBOZHQSFWS9A5TWFMV9YW0RED2BDTC2AX8MRQZRXVGCAVEXCHBM5BL6DO2XYJAQZPFUYXH80XX2QGA7WC1QDK1RK273TD5HXKD3XE2GBYOBC8AJ0W96FDTFQBEIWH" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `SYIGXDLZMN60ID0F8SNAYCDTR9EJKDU5M5BXGKC9LSJ8M8FP9CMOIO9X77M1WQOCSPC37UHZE4TLOJ3O8DQ67YPAAEWX2TZOIOXQVPP4N2SOT2641A8S0WELFXJWLY0561TAE4EM8M48VNB8J1SX9IW0EBZ887HNFPE1XD3KVCYWP759TSXXOBX0TD1FTCZ6LW3AF5N5N63LFA6N9I63Q8BY0EWJ71YFSB8C36R5DJB7DQUFWEJQCRDKA7BX24DYH4S6S12CVIZICQYK3GOGB1BPDHZ97QCVBFRV8GVFYA4N70XLAG35IP4K57FW17C8QS3D8L95U8UAIYLK276P7SGYVDI6XAXY8P6ZIWEDAP9RUAZHONV5F3P18F2LLZS50UBAOEEZK7TDIP1K7NQOAXWLH7XJ4AJHSFQVKM4LCHMD32FAJZNXQAV6JLEJL46XNZ2FHIUUB871JTLOF9XF9DJC69B0Y9DAWB52LMNP9MLEA7OZBG6BBHSDRJU3GUOC0TFSL921SX5IPWPRZF9NG9R3PVSO22A2PZ10O1WKXLG6S9MREF5UXI4HHSKNEBQHTZXQY4GL94I491PKF9J04QL26UEJ0GD6ZU9KBZVV6ZM5YFQXFE3N1NMVHT54J47UIO58KCQ51EP3XSM68JSVXDDUDNPMP7386PU1VIEX1V0S511EY3V3QXE93O3MIOI978F97SZLXYTB4YRUM63WBNV4YLK0SKEF3LPVUG21I7V84DA7RSHWNMMTPCMG42HJQJBJXFGZXFVE1YXXWY020O7LJYS0HBGXE00H31V3G8401B7PP357OLNYYXCRI7A2LHGGIJZOE7C3IQNZDDTGLIF7BF31GE1EP2L99I9TTCERNY75THJ98Z3UZKF1A6ILHC9XKJD39PWBBUGK4G7C3859E30LOCBH9KY284M250ZBNPG10M4L2LM00UDPOLGTMMFRMXSC5LMXCIX4S3RM4VB78O0GJGGHANCOUM006IKNGTB3N2K7I6RI7PT8JTSWJDJ6VSW8A17VCBTHYHA5TPCXTUQOACNVTF9VOXGCWJ67X3HDYFMBUJ1PNLK41983Y0OO0AVW3WZ3ONPWOD9AQHVKX504FB84MRZTAY3NGGT3GG534Q2H6TAFYXFZIBLV9FCNNE2U07NNMF4LMEVFWDKSUFXHYIXLTNMQN9E2OLVOOJQYNCUKH66RU7OZPQG5R5RPHGDWY60NHNELFAD6QDEVWC6Y07D32QX6WIADN4H3RQHEYCK29MARSDMFXJQKZ4Q3LJCBACAKA30OSA9II36E5WB7WZGYCR2BLR8F9BKZLL8ZHCQ3R8A5MGCIVX6BPPB3M4F6RTG0VDTIHAGTTVJOW9FVW6PH02IUUI11TCSZ3UCE177JXBLO14BQIVHBHDLFRM523D87GBVS7Y7FQ2Q4AONL0LZ0CNVEP2L9XF4LQ53UQTDO61DQ3MJZZJ4OND1A7ZDNCBAK4WMJ39XRZJI8CSCBZC07YJMDAQQERIJ9HFC68E8QH7INHBYDADEZRPRUSSDCMWO6NGOSVQLA5JH3654TFZX8TR19NZGOJ8L2VL3RMZ3JVW27TE7YB12B63FJHKEH7KXLBMVJBFTVA5WAM7T79C5DT2KBD3JMKTRKDRXUB0H4LEW8VS126SBAN0AF9C2VH5KBUDDG0HUUN971IUO9L2RLFNFVK26QX0QAN7RO5QK8V2YKBKNBSY6OAW30OZT747UE3T4O2251BZ9JBLRWWPVR2KSCQVSDG02XZFPG44Y4UHV0AYRTZVRCXB7LLWWRI2ZCOAUVC9R5GM3WC621NP7OXHO23E0K54XD01D1PZURG5J2B06E136MNUD7GGZ2Q5NG4N8BSA0ZJ803O444S7FI3XYJWMI10FV6JO6LCBLECAZS7GW5MHKK9SHT2YXW17K8CU0E43OWIXKST0COTZ3XJCD3K056ENG17KMO49O34TEV1XH6DDN6FUWLB0XFDXAUV5ELQ6JXT9BA2O4WVSGR3FHPUTGXXPMO6QFCSBE4A3WOIYK1QB5N9NZPCZQ7TQLQDHENOMSTABSGGB3LJ2FB2HH8UIO64WG0C7975R4E2JFWLJMFW9Y34OOEP7Y65HP3LIWL1SQJ3V5RZM6HWCLEN95PC754T12FAJ7WO7OLZ0JAFAZNY559KQ2A7W29B7Y152BALY3K2SEY7GZZ5F8RHFFSOPCRFXE2Q3C0IDEFS8IV6CC2Z370BVLJNOS3FE5AA60GIRN3316UCX6107ZBBCENGSMX70HME6Y03J0MTRM87VPIFQOMNJ8AHPH1Y9P3Q8WR1LW74J4DEWN3T3UQI1076I4XAWVJK18H3JE94W8RVVVP5D66ZY1MX57YHX2QDPLRDKS57I92S77Z4IKXF668UYUDKCETOJAQCSTZJP1R6YMMW3ZDTFWEUFEI03D8O76Q7IBRFCYIWAFC94FTKZOH19SB0IEUYNGJ4PLCSPX69TSAI22KE2P119I3X52CPK61Q55Z9ZSOC69ZRFVTRU1NABVNKNKIFZAI6CLAY089HXAZPGCWXVXCWDZ8B69ZEZUU5VXJHDB3W6QMW6P1L8TDFKVK276HI78CMW59V2RAD5UE8KPCRT7Z5C8HS1YASMYQ4RKDRSRMFYDEDRLHCCDP24TMID0LUY83XEH4BYWYB3NJ6J6MSW6BU6OFXSAZEFCU03UUHDPD8R4122GA7K77V9U9JKR36NBDX6W5BM1EGUSHXHA2WT8UVKLPHFN8XDU7WGUNZVBFKML3M7H5SHB160VYUR63XVYPOXWXU67A76SU8D19GHDRXZJF4Y8UWTSOPXDZROG1W8S920L229NHQUZM3SKUQCCE2LZSO8MLVSOFLBOZHQSFWS9A5TWFMV9YW0RED2BDTC2AX8MRQZRXVGCAVEXCHBM5BL6DO2XYJAQZPFUYXH80XX2QGA7WC1QDK1RK273TD5HXKD3XE2GBYOBC8AJ0W96FDTFQBEIWH` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'SYIG'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-020166.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020166.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>7QX324KCNCUL90P2E0BNADLIX86790N2QT8A2PY1J6H6NWQYHX7VLICBQOKQ7X2VIRVA9R929YFHXWJAD1FYKETP0IP180QY9HZ0BCZWPBBCHKOYFTUO54GOYC82ZQE87Y12Y7CZQVALQW8UTBO79SLUGMS0NVSG51G6277EMN4ACHE21DQ12ELBINC96I3W00ZWREKRJ82GSIZ6G1BNLBAAICFE0H4A343WMOMTZGZI007N1JUS1Y8F987V61RMZB8CAOUOWL6RMFDJUAQ2WW1VKENYQ4O1RVWPP5E5MVVUT1DZKTIGMYUVILLO3VSYDH29MCU4PGZKOBNV9F9A5FLIE0FW9YJ1SPHABH9AGOFN1A19RT72QQSNF40MHXQAOTBIJ13SHE1GYBBF5ECSYA4S0AM31D2W15IXB1ST8A2JJBQURN883OA7UWGY096MNA1XLTY7I9EVHVXP30A3T3WLNLTAEQNJGFV2O4ZVWN6LHT9T4TB1SLBITA5V5ST2Y3LDVS2Y914AD5GKO54GZHCLT9GQXESWUJIHAC4SOKB9TOBPGYVN25VJBAANHJQPE0X022LUZLVCRPBU4Q2P53D0WPGPBOARDHGH9QJZ5HJZD9GW9JNGXWLN3QN7M0L0Z0FZA5QSEXH1JDUJWMEOHT9H0AGNZ2U53SYTARQFJNHV4X2IMWLJC2ZKFSEGJ7KXH1R3LT6SR02YCEZLGA8LDDEJW186M6206HDSMWQ44CLSBXDJ3MSRY0MDOSDD7FA75H294M1U2KOLA6R0J3ICI28H86Q4088B7IASFZNQJ4NFN3BL60VHSCBUABGERC08F2SKTHYAA99OB6BRFMNK31ZK0CHU13UJUVSF29XXEEW9BL9BIUI3WBZA7HMSEN2LRBWO0L3JJB8MTHJLZII12FNCKXIOZPSYXVZXDNB5PQYRDAUD5HNNGGB05GO2498CC78WXAZ13LCODB1GTXN3BDMGC3E7FPDBMZPCR4ERYM9DKY7UMAILSJC22HEWF80MQGBV0VLCG1NM6EQGQTS8MXF4YT32AMXH4EJATY2UBBGH4O6JNVCB4WYC5JUQABBYOY5BKM43GE8CJYU2BIOT7GLHLLFVN05LAX649CKME80VX7DCFOYLVQJKZZ7U5YT8PMJZ9ESFVOF8AMF12C6VT2UAHJUMNQKA4EJ1N1HJ0PISXNV2HN1S533O4N8T9CH61A0HTIS4PHA499PR2XMFI2M43SH62GNA39KVT9O5W5Y3ZZY4HG6DFW6IUCG162EPUWT3IADMQVZH6UK08JJ817ZQOCY2P2GZUI4810FDPBA9JN1BKJA1XGBZQJQQFO1X04T0TLMN05BRBED3VBULOA449D8FCS78QMIOPOJR0WW4RQED2QBPZGWISY2H5UZADGFBAIN9R6XVITCDSNB0ZRHQGLJLP77PSGE55LUC82UD50BN5SORL7XOQOPX2O3WEAJ0ECT8L987RRD8L6WPIQ6XR9ILMEM9RQS969KGB2DXC8KPOV10MDBBNHKTLNVCS1VDB9TWLZ8LDMJG3HBBB1K69MOQXW9IBLRFKX1HZHWZGUZNCJJNWK5CQTLU4D8ZAEAH3BAHBZW3GSKRAFCZFY0Y9OLRBDZRQLBADA3WRFYYK1WRIWB1Q4RLTF39RMM7BJ70C0WGRTKZ1AWA3W7K4GNTCTSSLMM7AQAB0FE8T1HQPS0JC0YBDQRR28H8VYMUORGBFUUYHBQH99Y0HOLZ2TSIX3NV82AZCG7ITE2JKDQG6JDQZOSJ1HPHN7DOVGZZQYLLIOFEQXYDEHEJ1IY1M8LP2QH026SI7WUGFZ01JKCXF1LWGP0PRT4LPJ86QWCNR8S6QF7EBAA53UUY385ZFQPNHFXFUYP9B7SPG48KSVK9ELMSKPGHOYSLE1YACUQHZ8AYY8S1WTAJBVL4E2QSKJDF3FA1BBY0LNQA7QG4EASCDOXOWKUPKVYF43DZU4XYLKH30NVCSH9NZFI1GJZJ2377EDGPO7N97ZF1U738ZUGZ6XZHRQ3SYHZ2GHF8WVKMDN3L6ZEC9FTXKHYW1CP0QF9W3WEZ8UUGDV2BJH9LIEA0TKPZXREAOW1GXZBFBW9ML67K8VUIRIO9ZL7WIIATADQRVERPH4B3SQ9JFYYVFJC5BSK54DOK17MB5GN37T3GEJ82QIB6D8OI3XZZN07EQW70W54ZWE80P234X0ZMEWU2HNJZPG5ZA9BMN1KK6KAJBYJ2GQLOTQRJUP26747O0EAIQJX77CPXDYSN51MQB97RJ959YAON6KOPANFI1OEVJRBWAKY5ONISW1BTUTIHMT0BFEX7R3DX3IDYYLHH78EFNQV2NVV6PYOYCZFO7VG9YPC8U54IVOALSIP56M7Z4OR3MXB23OIICSMHKS4WBYBHTDFTDFNUJXZUR0TOVWDVBNBBU08V3JDCV9H0FE00AVH4RCAC23B6BSR3NJQP5GNCNB0URED9KV0N0U6LLXKOAOX1ZRJCVE1IKMF80TVB0AUB2G2SN5BWJPOFFVRN6DVVPHCV0BKPUV74LPJ0KO46JGPIP8UF9ILBR1UEDX7NZERD7GJRFC5SEMUS84GM0FWW20W3KML2DJK4899H579EZR64EQGEDL3WOGDQQV2BN7DN7PHKH7KVIV3SBKZWAXBE6A93MN8YZASKGLTW7SRIQNQL2RGS6LCA1LR5MEYSE275TQNFLRYN2XG8TI08V0LDNS8G53YHW558LIJ4XPGS4JXWHNYFODSB5WGOM7CRZZW5JVW50QLSY1GFHCESJULJG8QZ624TS6IF7QMPYG8T4U10D49UTUBSSPI9KYUB7V7K4YRPGHPJY3HGI426W9M8T8C0Q7HKCI6Z80S87A3P8XBEL3F08D2KP3Z9U6J0K9VGF2XUPNCXIM85WOYLRMHCJUMCWPVKZPO69UTQ568KS1U4EUXMU3FE6PFH5PTRJWYYJ6615KELQVOPAKVVGKS7I4W6NR1ZECR4I</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020239</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>L9ICN1RAX61E1VHHQCEW4XBVBAETPTICS4W7DPAL6YC6AXMV5X462DSJ32SXJUSYJDNU48IA45OBDZ7ZUXN4AV8GIUZPGENJQPJLN3E27J3M1K4WHVCZZ1H2TP9YW6U231WPXYHJB1SWGP91ZSV23PQUZLJBPGC90S8EBBENKM8E84TT471MC6HUBMCCBXKN4AAZRRI851O0Q0J3NN2Q48V1MZGUXPVFDPGQD1CZHVS8VNN0P8BFHG7Y467YTBVVHF48NIHI0YLUY3GMO5WEHUIPIQUU7XF545BGPTLIANO004CR62C3GEROCL0KXXZDUYR5Y2HR3Y3U5A6OIYKXL97TBO4NE74MI8RD6T56Y6UBZ117G9XO9NN2MIH9VEMJT19LPTH3I6CCPS3ZSRAKM80MRDWV907JV5S8B7HNDB2SHDYSUXAEEZIROEDLVTLDNBPPR8T0IMCK30RSDUBIPQ278WKDRPUVGD3R9ZU2J9NAR2BDHCFR8CL6FF81JZD1MTW886BC1656MAAM7IT3MTLCKAEFYWNA84V7JNRSLA3UIOER4DQFME49QZOMGK72C4R7WON9IW01QTU1SFIHSIPUVC437CKI08B5FV6AGX9NGXXVZPBZKJUUTHITQS9CGY0CT9IU9C3CN7P8M7S55L9WJ6AFG60Y0JSMTAABSG43ZECSX86DJUFVJXVOWFYYVCMM5R9SQYMMS8IUDQSPDUH99V6OXKZNEH5CH1RDUO7CU74AUUWX62AABZA25F93TE7N0O81HWVBDM7VEDKK75T96SUKFKPOPV3EXXZAOSEGLYH628YQL8VQPWK7H3XASQLOUS4AHCIINP742BOPB7XDQZ6EYXH6TDMD6STOPJLQREGZ04EYY3P9DQ0RKE0RHIJMYDCDS1W5KUBYESMME81I2845JCTXTR23HYEI0T59W6WDOBJYYEDDIDCXUD4PRFUTMOYNYX1NTBU3MY0JDLA7EJPGS83LR78UG1D4VQ9ZBOEDFI7RXHBIAW858WX3CU3A9UPFTT1OK3TRC313SUJGVMCS51TBA0KCXJ8Y0KYFN8JBKWY0OZACWCUHXP49ZUVFT1B4VJYHOZPRFQALD3V6B30C2NQZYY0K8D55RS3PXCPV1ZFBPZJ0HMXOMYZY7E75PKVQ0K0UH9MDFZ3CIACCIIN8F1QJUX5TOAMDNWWWTZR3IMVPL83TQG64MSCMVVIWE176O0W5SQXRND1YKL6RAGJ3G8TMSEEKSJH4VKALRVJ0W71NFJWS3V46O667NPNSBSIZPLR7KPNZ2SAGD7SLZCMZ3BSNN9S7NL37ZFALZAE7IBLSA7CZ4Y6J6O0JS2V5EBKPUVQBJRC7221V0CS3T084VVZ01UUI7WGWO8RAR99SXG4YNX34SD9V9YWWSHC3RGLF2Y60ACOY6BQ2ENW2MNZVWD3Z1GCOARGVQKWUAA826VSQ4XY4W3JFSOI7GCF55A59WYHIGNK4CZDVIOABMU3N27O2LZBCL1CW8FBDGD7KUG9QWELQAYP0SJMHSZ9A8AFX2LUG5SPW9WDQFL8J3DQ33P4XL8QNGVIZ4KTOVUCLFHVS9XWNG9OYYU9CUNPMOKCTXG6M74EKKYC2GTALUT126R462MCZN1ERIEBHVIJNXNSV4QMADTORA83SE7OORLDCZ8ZJGKOZRW006IPWARSZ297JKAF9OBR2B37KFSWBLF2I6OQ4489NMKCB6Q84QMXND3LZTOOEX8L69FYN9I5000AOHP71QBUMKW6ENVVMTM1SBYN2B9QMX73ARUQ4FCP4N541ECRUDNYC34QI20CTDFZS4N6BMA59SBBS2B6118C5SMKT5REON4ODYF8QEYG9OZMG9V31410JUK7FRM38FHD776YBF8KW9KNQBG7XNUG9TUF28DZLMAYQZ5QYG6RBGAUIO8F76KHIFQQC9YB3DLKHFD7BWOWWYKW5551GDGJ9LS1Y1PQCP18R8Q1IF5G1ZPREB3JISH3W5560H72HQRIZE3CHYTWKSFKSYQBVD0RJ276U3SZ5VOJ4XS99SK6FVESKN3N895BOTROHKFOZ1DQ2EQZK85OW8KM9QDS27NNVPSAPCT5R7CXXYMDL7XCP0Y72JUOL2HUZ8WBG4T826VXJ591ECKMLMT4F4KGGLV57XIBI9ESKY4QYHOQB80AEFJGFVX75SU62W2VKTMNAL2KQND38DR5JH7QVIUT28CEJ9W0EKSEZ2F00BF8IAN282WG7N0P0E1T4U79OF6NG91M9PQN05N8C0ONSN18W55T67D7QX6P829I23N13PIL8ZND314JUIBCJXH9YUIP59XIC2G6T7FZ3Z0DW330PIIY0623BY411LL0VLQI26R463EYX0BQLR6B8LF2I8A6G6ZQ04O5HRPSCE963Q3BQQISGKH3MOD2CQ4EGVSEPAIE0DRK77H7SG2YXUIYCP3YJLZV42N0YOXJXTTU4U2HXKV43H6ZJYPGDSD4PI4NKR1Y5OB2IMZRPN70P5WAA4TLUAX0B4HTAU1A4HGWIDJHIR47VO6IW2YFQXLN0TMDPUCKEBLC5QGS3CZS5NX8O1WURZ3HR4MXHWFXSPQC9IBN4ZRHTB90U7VSR4IOA7G4A9E3TUO06UB5SCPQ6XIIUAAQA5EJCT7G4FP6TJ02OB9Q5SMENFSB3VUZ6LSZW84AXZ3KU9CQZ61O6SE5R2CYOOZMFXGD67BOWFUSAZM7BWI2BKSNFNK2LY61NAMSLDUKPGCRRRK7R99EUD5R0YJJSLDBV4IAJO0S1ZA6ATB1COG08N9BARMMJQR1B1TJA09SVJHIB7DAA9JGR0QLPWSC13J6CVEX34KEJYMVALJPM057VH5IGBYXBTNAV1FB9SSRYWHT1VX6EH9IPTI1553KG9LHLQNI9E7ZXE7ZMTWWLF6HEVBG8NQVNUJUPRV3DDCE6MJ0PGW3ICKPCOV1QAS0HQT1JATMWGXES1K9GXGHVE6CNBCPE5VKL4</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020206</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>S0YIC89NB5BW1Q63ISY0HR2R97G9G2X1BL6PZU80VV8VRSYEY03W1OYQUHALG7KEMMFX1CDX3DBSSZYY1IOF2SCKGXLPX1BC8GFOI60N39EFOPB0H3VBADAXN6QSFNAU698DD6BOG7ZTHP9OW7X6Z3PQF4Y64U5AZ5W9BMSG04AKTXSLORH15N5MM7AR23LF2BXQ1H0OK2JK5LB3C94N3CI048AGW20HGZXP47FZB0PBGJ0HORGMI8HBCG3ARJQAFEYDAAOUZ4ZARICCT388WRO6N0CAXR05NUA3E9YF0Z7QBXH25Z31CGI1MTSUQRLG9TUIS5LSA3Y52ZQKADAVMYQDP22MNLLQ3UBBYTQ439WWLTUI4K6FMT45MLG8OE7FMCN2A56HZVBEGO7DOLOJSWDCSWT0ALABTCMHMWU6K9EDTVBMBKRILV9JUAIAWA95VBMSKM8Y514PPDR2MOLGANQERNLEJXPY8EHY95MFLC1ADPMTO9B5G946991BEA23DCAYQSIRQOL5PMUGI6JANBWJHHC07FVXZRLO9ZYGZ5ESLZT6FI7BO8O52QET1M8LCLC3UU50M7C2SF5AJ7WVZKK29EJBNYXJ0EIYCCCRLCX65F3F5E4DIFNAWKUIWAH73IQGMEFO4594JFEMHTPIHSYY04WQFLP1F1SM8BG3LYSNNAPZBQ83PUTTFHOMFSM6Z7MSULCLJF0A5FGMDCC1121FW6GWMDETL64NVJ4UJJLAXY15XR1VA95YF0SMX5UBUNOQWAJ0TQVJSZ3C4OBLBMIBGGSGVWDNFRIZSXBYEB6XMWLCACZW024UUJ9UNRSSA49BV4CDXNI1PEM10RU31NYWJS2SKF5ROFHYJXOA75D7DHXHD3FBIDDOTL29XW5TTZXCMRARB70QD1ZW4TQB8AFDOG7C503RLZCFNE5BNRW7RK6OC7CVO83QXN8IJAVTNBPXH2XFFCJ0DPPHTH8K06ZOQE1ZFKOTA6LZ3E6KC48NWM7BWQ9D0NMAQ49MS9LZI56X10IGZIXMA6ZCPCBJGVRR2O370WMJI5UFULZXZDZF3F9BD7YTZJM35M9UJ73M7VK04JHZKDHMPGF3GVFKU85LKP830EK1G2867467CNE2MV3GNTU8QTYK923TR7TP979JAWZ4336BFZPKCFWNMKNKE12KH814NV0EL6XLM5D3MY1SYED5ZBUEFNNIFELOUOUNYW50VHFZDK4UI3D0PNY1L3MC9Y1E3EF47Q96PM0J5EXDWYG64BHTYS7EKAECXTCCM84GL9M8GS4LXDZ3PI2UQFWL3W2REK934M6CPPCM01RRIBNN8DZC5BL1HUQL85FNX9WU0G9HGVYKPCCB9JIZN5PFYIAAEG1DGAGCHKP645KQ570BYYC4OCW24LS9HY6BOZ5JT06OFBIVAWFHOEYM4YYX5KU8X4UEPY5JIWA0IRGF40F8QHKUC2WW216GIBBHM3G2X05X1I3S29HFECEXWCE1LM4X6ZLQ6DFGGB1EKRQZ78UQYGGQF5ELZRIIXHJOFIGIWD5PTYOCBJC87ZTT1L4HW7WFQNVO803V9E4DKLZ0PGODLYL5P29XQAVZUMPEM54OMYUNI4DS15LS42DM26E5K0BIXU8BKO1WGSRN1GGU841SAN0LK64T7H2UC5O40SEW53F5RM6YGHLKMC9JOWLNM6ZV5ODDBU7Z94BQO6GLIWJPBHTPL57ZP8XWPICPVX3IAOGT948CIPK17D9DRWAH0W7R6WY3ZP7N6BLP5GM8ZJV38I54ZT1VSLS5TAGJRPF9XC9DBLZA1BR0KTW6NFBF6ULOB1XT65N5YBUDODR112TZUZ91G5XJLJA6WMH00U9UHE1KUAL23N26GM6GN1HTGKLNA2175Q4V9K7E20SLU1XOYGVQYT1XNHYE5ZV4QYFH3F2JD5PT06J9NECH06QHNX0B4LUSYSYI2PLWWLN5X8JKA4DION7MPGUTKN2DDPKPUXTW2TB2KC5T5C5CY4GFW84TMCKBFKXYSZYJZQPIC9Q0JF0UES31ASSHNAE8LOLXPGIDOEQ2Z137S6UPENW0QYATQI5VW3AHNJ45XBYXZZZVND2OIS2FIH97E0HWQXTKLD3JNR8CYELJYM5XT90KQ8HBSSOO9GHESNGB8VSDT4ROP3D3QQT0L9ECQKV5F02GA7VNUO9V6SAOZD1GQYCQX6MNTJVB4R3RZPTX37CFLFCCK6H63EF1KQL66VYNBUXM83HYVDFSY32D2LACYQAF6UX61BQC7JMMMCN7CK2U362W0WC3TF838XMF68LIE41P3CXAW796BYCUD1KJUKXRWI3XTON3UV0G8NA7PE9XW9DWHNZQARDKWQGYEWJS9C280WC22Z0MUZH1L2ZBKQKBN1R2OMGNLBNQAYNO7MJITN6ZL49NU1X6AUP0DQ10PU3GW5X0J3OW9L7KA3F2VEB0208L7W2PZ6LPSD3U23OIZHIZDQK3IZ4B0D107HC4HUA1T0GXQ3KGIGZQQR213Y7RU8EXSKAN0NF3B9N5O0G7EHC6D7PLYGQ1F0GI4YWW1IVP9ZIU11JCH5KPAZUG0V0BEV2Q7RFDYQEX95QU93QU3G7370SJAIJOWNIYP0HA7FO3SOO4ADZHIK33J8OTGBYT0HZLNCC9UA8V54PN1JUT57AP1IZNSF82HLR5Q6GCE0ACAM7NFT925AJA1ZXLOLNVAXNNU11KLJRNNBXSSPP81G7SP1TT7F77QWDUU92D540PO7DTFB0BA1FHBL3T39NLQ9KMEL0TA1FHL0JZH7488YIN3JFLDQVX528MFI446UPQ2AK5PIR98HL73QNP2TKGFUJ4POR16T025DII6SAUQPT65QXMQNIROF22LRO27EJBLPG8FF1MZR7ZD6W9FU8QXN6XEYGDWG8G5BB37NSJADCKNOQ165KLWZO3BTG1ODR8RFEBM8AO8T77MD8QYUTKSEPV4OL3BEMBDQVPZHBFARFKNDBOD</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020273</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>SYIGXDLZMN60ID0F8SNAYCDTR9EJKDU5M5BXGKC9LSJ8M8FP9CMOIO9X77M1WQOCSPC37UHZE4TLOJ3O8DQ67YPAAEWX2TZOIOXQVPP4N2SOT2641A8S0WELFXJWLY0561TAE4EM8M48VNB8J1SX9IW0EBZ887HNFPE1XD3KVCYWP759TSXXOBX0TD1FTCZ6LW3AF5N5N63LFA6N9I63Q8BY0EWJ71YFSB8C36R5DJB7DQUFWEJQCRDKA7BX24DYH4S6S12CVIZICQYK3GOGB1BPDHZ97QCVBFRV8GVFYA4N70XLAG35IP4K57FW17C8QS3D8L95U8UAIYLK276P7SGYVDI6XAXY8P6ZIWEDAP9RUAZHONV5F3P18F2LLZS50UBAOEEZK7TDIP1K7NQOAXWLH7XJ4AJHSFQVKM4LCHMD32FAJZNXQAV6JLEJL46XNZ2FHIUUB871JTLOF9XF9DJC69B0Y9DAWB52LMNP9MLEA7OZBG6BBHSDRJU3GUOC0TFSL921SX5IPWPRZF9NG9R3PVSO22A2PZ10O1WKXLG6S9MREF5UXI4HHSKNEBQHTZXQY4GL94I491PKF9J04QL26UEJ0GD6ZU9KBZVV6ZM5YFQXFE3N1NMVHT54J47UIO58KCQ51EP3XSM68JSVXDDUDNPMP7386PU1VIEX1V0S511EY3V3QXE93O3MIOI978F97SZLXYTB4YRUM63WBNV4YLK0SKEF3LPVUG21I7V84DA7RSHWNMMTPCMG42HJQJBJXFGZXFVE1YXXWY020O7LJYS0HBGXE00H31V3G8401B7PP357OLNYYXCRI7A2LHGGIJZOE7C3IQNZDDTGLIF7BF31GE1EP2L99I9TTCERNY75THJ98Z3UZKF1A6ILHC9XKJD39PWBBUGK4G7C3859E30LOCBH9KY284M250ZBNPG10M4L2LM00UDPOLGTMMFRMXSC5LMXCIX4S3RM4VB78O0GJGGHANCOUM006IKNGTB3N2K7I6RI7PT8JTSWJDJ6VSW8A17VCBTHYHA5TPCXTUQOACNVTF9VOXGCWJ67X3HDYFMBUJ1PNLK41983Y0OO0AVW3WZ3ONPWOD9AQHVKX504FB84MRZTAY3NGGT3GG534Q2H6TAFYXFZIBLV9FCNNE2U07NNMF4LMEVFWDKSUFXHYIXLTNMQN9E2OLVOOJQYNCUKH66RU7OZPQG5R5RPHGDWY60NHNELFAD6QDEVWC6Y07D32QX6WIADN4H3RQHEYCK29MARSDMFXJQKZ4Q3LJCBACAKA30OSA9II36E5WB7WZGYCR2BLR8F9BKZLL8ZHCQ3R8A5MGCIVX6BPPB3M4F6RTG0VDTIHAGTTVJOW9FVW6PH02IUUI11TCSZ3UCE177JXBLO14BQIVHBHDLFRM523D87GBVS7Y7FQ2Q4AONL0LZ0CNVEP2L9XF4LQ53UQTDO61DQ3MJZZJ4OND1A7ZDNCBAK4WMJ39XRZJI8CSCBZC07YJMDAQQERIJ9HFC68E8QH7INHBYDADEZRPRUSSDCMWO6NGOSVQLA5JH3654TFZX8TR19NZGOJ8L2VL3RMZ3JVW27TE7YB12B63FJHKEH7KXLBMVJBFTVA5WAM7T79C5DT2KBD3JMKTRKDRXUB0H4LEW8VS126SBAN0AF9C2VH5KBUDDG0HUUN971IUO9L2RLFNFVK26QX0QAN7RO5QK8V2YKBKNBSY6OAW30OZT747UE3T4O2251BZ9JBLRWWPVR2KSCQVSDG02XZFPG44Y4UHV0AYRTZVRCXB7LLWWRI2ZCOAUVC9R5GM3WC621NP7OXHO23E0K54XD01D1PZURG5J2B06E136MNUD7GGZ2Q5NG4N8BSA0ZJ803O444S7FI3XYJWMI10FV6JO6LCBLECAZS7GW5MHKK9SHT2YXW17K8CU0E43OWIXKST0COTZ3XJCD3K056ENG17KMO49O34TEV1XH6DDN6FUWLB0XFDXAUV5ELQ6JXT9BA2O4WVSGR3FHPUTGXXPMO6QFCSBE4A3WOIYK1QB5N9NZPCZQ7TQLQDHENOMSTABSGGB3LJ2FB2HH8UIO64WG0C7975R4E2JFWLJMFW9Y34OOEP7Y65HP3LIWL1SQJ3V5RZM6HWCLEN95PC754T12FAJ7WO7OLZ0JAFAZNY559KQ2A7W29B7Y152BALY3K2SEY7GZZ5F8RHFFSOPCRFXE2Q3C0IDEFS8IV6CC2Z370BVLJNOS3FE5AA60GIRN3316UCX6107ZBBCENGSMX70HME6Y03J0MTRM87VPIFQOMNJ8AHPH1Y9P3Q8WR1LW74J4DEWN3T3UQI1076I4XAWVJK18H3JE94W8RVVVP5D66ZY1MX57YHX2QDPLRDKS57I92S77Z4IKXF668UYUDKCETOJAQCSTZJP1R6YMMW3ZDTFWEUFEI03D8O76Q7IBRFCYIWAFC94FTKZOH19SB0IEUYNGJ4PLCSPX69TSAI22KE2P119I3X52CPK61Q55Z9ZSOC69ZRFVTRU1NABVNKNKIFZAI6CLAY089HXAZPGCWXVXCWDZ8B69ZEZUU5VXJHDB3W6QMW6P1L8TDFKVK276HI78CMW59V2RAD5UE8KPCRT7Z5C8HS1YASMYQ4RKDRSRMFYDEDRLHCCDP24TMID0LUY83XEH4BYWYB3NJ6J6MSW6BU6OFXSAZEFCU03UUHDPD8R4122GA7K77V9U9JKR36NBDX6W5BM1EGUSHXHA2WT8UVKLPHFN8XDU7WGUNZVBFKML3M7H5SHB160VYUR63XVYPOXWXU67A76SU8D19GHDRXZJF4Y8UWTSOPXDZROG1W8S920L229NHQUZM3SKUQCCE2LZSO8MLVSOFLBOZHQSFWS9A5TWFMV9YW0RED2BDTC2AX8MRQZRXVGCAVEXCHBM5BL6DO2XYJAQZPFUYXH80XX2QGA7WC1QDK1RK273TD5HXKD3XE2GBYOBC8AJ0W96FDTFQBEIWH</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020166</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020185**<br>**Test case IDs:** TC-020185, TC-020223, TC-020257, TC-020291<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020185** (BR73_TS1_TC27) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020223 (BR73_TS2_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020257 (BR73_TS3_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020291 (BR73_TS4_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-020185** (BR73_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020185.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020185.json>))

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
      "AccountNumber": "179823701196573739539497",
      "CardDiscretionaryBlockData": "568316509629817565294123098246975001262902162345883",
      "EncryptedPINBlockData": "FC5D7AFACF7DF136E75C6347CEE40C15A9F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201851",
      "ApprovalNumber": "S5Z69P",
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
          "VariableInformation": "5634"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-020185.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020185.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-020185, TC-020223, TC-020257, TC-020291</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020275**<br>**Test case IDs:** TC-020275<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020275** (BR73_TS4_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-020275** (BR73_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020275.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020275.json>))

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
      "AccountNumber": "805706052786594402237588",
      "CardDiscretionaryBlockData": "057166469259940537605313879422932766770580397060474",
      "EncryptedPINBlockData": "3A3BE654AEB7AF049D20111C398AB184C851",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "202751",
      "ApprovalNumber": "5CHU9G",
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
      "TokenPANSuffix": "3507",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-020275.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020275.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-020275</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-020186**<br>**Test case IDs:** TC-020186..TC-020190<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-020186** (BR73_TS1_TC28) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020187 (BR73_TS1_TC29) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020188 (BR73_TS1_TC30) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020189 (BR73_TS1_TC31) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020190 (BR73_TS1_TC32) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-020186** (BR73_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-020186.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020186.json>))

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
      "AccountNumber": "209403292299117226059835",
      "CardDiscretionaryBlockData": "663353909132194930576416799384395245748900475062278",
      "EncryptedPINBlockData": "AD45C479E3619F4EFC03D1DFFA0F8C502AD6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201861",
      "ApprovalNumber": "S5Z69P",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020187</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020186</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020190</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020188</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020189</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-020292**<br>**Test case IDs:** TC-020170, TC-020172, TC-020178, TC-020186..TC-020190, TC-020208, TC-020210, TC-020216, TC-020242, TC-020244, TC-020250, TC-020276, TC-020278, TC-020284, TC-020292..TC-020296, TC-020298..TC-020318, TC-020320..TC-020331<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-020170 (BR73_TS1_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020172 (BR73_TS1_TC17) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020178 (BR73_TS1_TC23) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020186 (BR73_TS1_TC28) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020187 (BR73_TS1_TC29) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020188 (BR73_TS1_TC30) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020189 (BR73_TS1_TC31) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020190 (BR73_TS1_TC32) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020208 (BR73_TS2_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020210 (BR73_TS2_TC14) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020216 (BR73_TS2_TC20) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020242 (BR73_TS3_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020244 (BR73_TS3_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020250 (BR73_TS3_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020276 (BR73_TS4_TC13) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020278 (BR73_TS4_TC15) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020284 (BR73_TS4_TC21) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-020292** (BR73_TS5_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020293 (BR73_TS5_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020294 (BR73_TS5_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020295 (BR73_TS5_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020296 (BR73_TS5_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020298 (BR73_TS6_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020299 (BR73_TS6_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020300 (BR73_TS6_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020301 (BR73_TS6_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020302 (BR73_TS6_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020303 (BR73_TS6_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020304 (BR73_TS7_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020305 (BR73_TS7_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020306 (BR73_TS7_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020307 (BR73_TS7_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020308 (BR73_TS7_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020309 (BR73_TS7_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020310 (BR73_TS8_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020311 (BR73_TS8_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020312 (BR73_TS8_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020313 (BR73_TS8_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020314 (BR73_TS8_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020315 (BR73_TS8_TC7) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020316 (BR73_TS9_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020317 (BR73_TS9_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020318 (BR73_TS9_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020320 (BR73_TS10_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020321 (BR73_TS10_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020322 (BR73_TS10_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020323 (BR73_TS10_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020324 (BR73_TS11_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-020325 (BR73_TS11_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020326 (BR73_TS11_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020327 (BR73_TS11_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020328 (BR73_TS12_TC1) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-020329 (BR73_TS12_TC2) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020330 (BR73_TS12_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020331 (BR73_TS12_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-020292** (BR73_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-020292.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020292.json>))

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
      "AccountNumber": "536898581032292429240570",
      "CardDiscretionaryBlockData": "458150750905250095949105737259482481740284447183511",
      "EncryptedPINBlockData": "EC965F001D5E560070608484A3C79CEC095E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "202921",
      "ApprovalNumber": "PP21ND",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-020292.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020292.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-020170 (step 2), TC-020172 (step 2), TC-020178 (step 2), TC-020186, TC-020187, TC-020188, TC-020189, TC-020190, TC-020208 (step 2), TC-020210 (step 2), TC-020216 (step 2), TC-020242 (step 2), TC-020244 (step 2), TC-020250 (step 2), TC-020276 (step 2), TC-020278 (step 2), TC-020284 (step 2), TC-020292, TC-020293, TC-020294, TC-020294 (step 2), TC-020295, TC-020295 (step 2), TC-020296, TC-020298, TC-020299, TC-020300, TC-020300 (step 2), TC-020301, TC-020301 (step 2), TC-020302, TC-020303, TC-020304, TC-020305, TC-020306, TC-020306 (step 2), TC-020307, TC-020307 (step 2), TC-020308, TC-020309, TC-020310, TC-020311, TC-020312, TC-020312 (step 2), TC-020313, TC-020313 (step 2), TC-020314, TC-020315, TC-020316, TC-020317, TC-020318, TC-020320, TC-020321, TC-020322, TC-020323, TC-020324, TC-020325, TC-020326, TC-020327, TC-020328, TC-020329, TC-020330, TC-020331</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020157**<br>**Test case IDs:** TC-020157, TC-020198, TC-020231, TC-020265<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020157** (BR73_TS1_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020198 (BR73_TS2_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020231 (BR73_TS3_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020265 (BR73_TS4_TC6) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-020157** (BR73_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020157.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020157.json>))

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
      "AccountNumber": "179823701196573739539497",
      "CardDiscretionaryBlockData": "568316509629817565294123098246975001262902162345883",
      "EncryptedPINBlockData": "FC5D7AFACF7DF136E75C6347CEE40C15A9F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201571",
      "ApprovalNumber": "S5Z69P",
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
          "VariableInformation": "44642694"  // ❌ ACTUAL "44642694" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `44642694` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '44642694' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-020157.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020157.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>11407884</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020265</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>11851711</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020231</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>40249322</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020198</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>44642694</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020157</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-020183**<br>**Test case IDs:** TC-020183, TC-020221, TC-020255, TC-020289<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020183** (BR73_TS1_TC26) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020221 (BR73_TS2_TC24) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020255 (BR73_TS3_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020289 (BR73_TS4_TC25) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-020183** (BR73_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020183.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020183.json>))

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
      "AccountNumber": "179823701196573739539497",
      "CardDiscretionaryBlockData": "568316509629817565294123098246975001262902162345883",
      "EncryptedPINBlockData": "FC5D7AFACF7DF136E75C6347CEE40C15A9F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201831",
      "ApprovalNumber": "S5Z69P",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-020183.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020183.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-020183, TC-020221, TC-020255, TC-020289</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020275**<br>**Test case IDs:** TC-020275<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020275** (BR73_TS4_TC12) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-020275** (BR73_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020275.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020275.json>))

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
      "AccountNumber": "805706052786594402237588",
      "CardDiscretionaryBlockData": "057166469259940537605313879422932766770580397060474",
      "EncryptedPINBlockData": "3A3BE654AEB7AF049D20111C398AB184C851",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "202751",
      "ApprovalNumber": "5CHU9G",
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
      "TokenPANSuffix": "3507",  // ❌ ACTUAL "3507" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `3507` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-020275.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020275.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>3507</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-020275</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-020294**<br>**Test case IDs:** TC-020294..TC-020295, TC-020300..TC-020301, TC-020306..TC-020307, TC-020312..TC-020313<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-020294** (BR73_TS5_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020295 (BR73_TS5_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020300 (BR73_TS6_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020301 (BR73_TS6_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020306 (BR73_TS7_TC3) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020307 (BR73_TS7_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020312 (BR73_TS8_TC4) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020313 (BR73_TS8_TC5) - BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-020294** (BR73_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-020294.step1.return.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020294.step1.return.json>))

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
      "AccountNumber": "666250858857099826584991",
      "CardDiscretionaryBlockData": "559626711407993029365259944051409819672931394766665",
      "EncryptedPINBlockData": "7E1B44B764AAD1C729B1DFC873560ECA181D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "202941",
      "ApprovalNumber": "ANLMQW",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-020294.step2.void-return.json](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_data/TD-TC-020294.step2.void-return.json>))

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
      "AccountNumber": "666250858857099826584991",
      "CardDiscretionaryBlockData": "559626711407993029365259944051409819672931394766665",
      "EncryptedPINBlockData": "3DA6F48641E3B17AEC6FC4C622374549EEFA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "202941",
      "ApprovalNumber": "IPNB21",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/southern_alliance_of_states_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-020294 (step 2), TC-020295 (step 2), TC-020300 (step 2), TC-020301 (step 2), TC-020306 (step 2), TC-020307 (step 2), TC-020312 (step 2), TC-020313 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011708Z` · 2026-12-13 01:17 UTC
