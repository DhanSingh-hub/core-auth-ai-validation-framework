# Full-run-11_Dec - lockheed_martin_ins_ebt (BR74 BUYPASS ATL105 Lockheed Martin INS EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/lockheed_martin_ins_ebt](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt>) - BR `lockheed_martin_ins_ebt` (BR74 BUYPASS ATL105 Lockheed Martin INS EBT, build `full-atl105-eaf3c0f2cf`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-020335**<br>**Test case IDs:** TC-020335..TC-020336, TC-020338..TC-020340, TC-020342..TC-020343, TC-020347..TC-020351, TC-020353..TC-020365, TC-020368, TC-020370..TC-020377, TC-020379..TC-020381, TC-020383..TC-020384, TC-020388..TC-020391, TC-020393..TC-020403, TC-020405..TC-020406, TC-020408..TC-020410, TC-020412..TC-020414, TC-020416..TC-020417, TC-020421..TC-020424, TC-020426..TC-020437, TC-020439..TC-020440, TC-020442..TC-020444, TC-020446..TC-020448, TC-020450..TC-020451, TC-020455..TC-020458, TC-020460..TC-020471, TC-020473..TC-020474, TC-020476..TC-020481, TC-020483..TC-020503, TC-020505..TC-020516<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-020335** (BR74_TS1_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020336 (BR74_TS1_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-020338 (BR74_TS1_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020339 (BR74_TS1_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-020340 (BR74_TS1_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-020342 (BR74_TS1_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020343 (BR74_TS1_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-020347 (BR74_TS1_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020348 (BR74_TS1_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-020349 (BR74_TS1_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-020350 (BR74_TS1_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-020351 (BR74_TS1_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020353 (BR74_TS1_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-020354 (BR74_TS1_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020355 (BR74_TS1_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020356 (BR74_TS1_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020357 (BR74_TS1_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020358 (BR74_TS1_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-020359 (BR74_TS1_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-020360 (BR74_TS1_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020361 (BR74_TS1_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020362 (BR74_TS1_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020363 (BR74_TS1_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020364 (BR74_TS1_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020365 (BR74_TS1_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020368 (BR74_TS1_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020370 (BR74_TS1_TC27) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020371 (BR74_TS1_TC28) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020372 (BR74_TS1_TC29) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020373 (BR74_TS1_TC30) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020374 (BR74_TS1_TC31) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020375 (BR74_TS1_TC32) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020376 (BR74_TS2_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020377 (BR74_TS2_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020379 (BR74_TS2_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020380 (BR74_TS2_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020381 (BR74_TS2_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020383 (BR74_TS2_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020384 (BR74_TS2_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020388 (BR74_TS2_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020389 (BR74_TS2_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020390 (BR74_TS2_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020391 (BR74_TS2_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020393 (BR74_TS2_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020394 (BR74_TS2_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020395 (BR74_TS2_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020396 (BR74_TS2_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020397 (BR74_TS2_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020398 (BR74_TS2_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020399 (BR74_TS2_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020400 (BR74_TS2_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020401 (BR74_TS2_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020402 (BR74_TS2_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020403 (BR74_TS2_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020405 (BR74_TS2_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020406 (BR74_TS2_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020408 (BR74_TS2_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020409 (BR74_TS3_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020410 (BR74_TS3_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020412 (BR74_TS3_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020413 (BR74_TS3_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020414 (BR74_TS3_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020416 (BR74_TS3_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020417 (BR74_TS3_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020421 (BR74_TS3_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020422 (BR74_TS3_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020423 (BR74_TS3_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020424 (BR74_TS3_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020426 (BR74_TS3_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-020427 (BR74_TS3_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020428 (BR74_TS3_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020429 (BR74_TS3_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020430 (BR74_TS3_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020431 (BR74_TS3_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020432 (BR74_TS3_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020433 (BR74_TS3_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020434 (BR74_TS3_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020435 (BR74_TS3_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020436 (BR74_TS3_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020437 (BR74_TS3_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020439 (BR74_TS3_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020440 (BR74_TS3_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020442 (BR74_TS3_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020443 (BR74_TS4_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020444 (BR74_TS4_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020446 (BR74_TS4_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020447 (BR74_TS4_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020448 (BR74_TS4_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020450 (BR74_TS4_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020451 (BR74_TS4_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020455 (BR74_TS4_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020456 (BR74_TS4_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020457 (BR74_TS4_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020458 (BR74_TS4_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020460 (BR74_TS4_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020461 (BR74_TS4_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020462 (BR74_TS4_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020463 (BR74_TS4_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020464 (BR74_TS4_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020465 (BR74_TS4_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020466 (BR74_TS4_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020467 (BR74_TS4_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020468 (BR74_TS4_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020469 (BR74_TS4_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020470 (BR74_TS4_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020471 (BR74_TS4_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020473 (BR74_TS4_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020474 (BR74_TS4_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020476 (BR74_TS4_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020477 (BR74_TS5_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020478 (BR74_TS5_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020479 (BR74_TS5_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020480 (BR74_TS5_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020481 (BR74_TS5_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020483 (BR74_TS6_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020484 (BR74_TS6_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020485 (BR74_TS6_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020486 (BR74_TS6_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020487 (BR74_TS6_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020488 (BR74_TS6_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020489 (BR74_TS7_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020490 (BR74_TS7_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020491 (BR74_TS7_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020492 (BR74_TS7_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020493 (BR74_TS7_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020494 (BR74_TS7_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020495 (BR74_TS8_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020496 (BR74_TS8_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020497 (BR74_TS8_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020498 (BR74_TS8_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020499 (BR74_TS8_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020500 (BR74_TS8_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020501 (BR74_TS9_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020502 (BR74_TS9_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020503 (BR74_TS9_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020505 (BR74_TS10_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020506 (BR74_TS10_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020507 (BR74_TS10_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020508 (BR74_TS10_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020509 (BR74_TS11_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-020510 (BR74_TS11_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020511 (BR74_TS11_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020512 (BR74_TS11_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020513 (BR74_TS12_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-020514 (BR74_TS12_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020515 (BR74_TS12_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020516 (BR74_TS12_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-020335** (BR74_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020335.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020335.json>))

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
      "AccountNumber": "526274862060452366243724",
      "CardDiscretionaryBlockData": "239793128981502190220654417471722857825600648928603",
      "EncryptedPINBlockData": "1AA82B913911C61A80BBEE8524152D04613B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203351",
      "ApprovalNumber": "6QJKIF",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-020335.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020335.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-020431 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-020509, TC-020510, TC-020511, TC-020512</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-020429 (step 2), TC-020430 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-020409, TC-020410, TC-020412, TC-020413, TC-020414, TC-020416, TC-020417, TC-020421, TC-020422, TC-020423, TC-020424, TC-020426, TC-020427, TC-020427 (step 2), TC-020428, TC-020428 (step 2), TC-020429, TC-020430, TC-020431, TC-020432, TC-020432 (step 2), TC-020432 (step 3), TC-020433, TC-020433 (step 2), TC-020434, TC-020434 (step 2), TC-020434 (step 3), TC-020434 (step 4), TC-020435, TC-020435 (step 2), TC-020436, TC-020436 (step 2), TC-020437, TC-020439, TC-020440, TC-020442, TC-020489, TC-020490, TC-020491, TC-020491 (step 2), TC-020492, TC-020492 (step 2), TC-020493, TC-020494</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-020359 (step 2), TC-020397 (step 2), TC-020465 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-020501, TC-020502, TC-020503, TC-020505, TC-020506, TC-020507, TC-020508, TC-020513, TC-020514, TC-020515, TC-020516</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-020357 (step 2), TC-020358 (step 2), TC-020395 (step 2), TC-020396 (step 2), TC-020463 (step 2), TC-020464 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-020335, TC-020336, TC-020338, TC-020339, TC-020340, TC-020342, TC-020343, TC-020347, TC-020348, TC-020349, TC-020350, TC-020351, TC-020353, TC-020354, TC-020355, TC-020355 (step 2), TC-020356, TC-020356 (step 2), TC-020357, TC-020358, TC-020359, TC-020360, TC-020360 (step 2), TC-020360 (step 3), TC-020361, TC-020361 (step 2), TC-020362, TC-020362 (step 2), TC-020362 (step 3), TC-020362 (step 4), TC-020363, TC-020363 (step 2), TC-020364, TC-020364 (step 2), TC-020365, TC-020368, TC-020370, TC-020371, TC-020372, TC-020373, TC-020374, TC-020375, TC-020376, TC-020377, TC-020379, TC-020380, TC-020381, TC-020383, TC-020384, TC-020388, TC-020389, TC-020390, TC-020391, TC-020393, TC-020393 (step 2), TC-020394, TC-020394 (step 2), TC-020395, TC-020396, TC-020397, TC-020398, TC-020398 (step 2), TC-020398 (step 3), TC-020399, TC-020399 (step 2), TC-020400, TC-020400 (step 2), TC-020400 (step 3), TC-020400 (step 4), TC-020401, TC-020401 (step 2), TC-020402, TC-020402 (step 2), TC-020403, TC-020405, TC-020406, TC-020408, TC-020443, TC-020444, TC-020446, TC-020447, TC-020448, TC-020450, TC-020451, TC-020455, TC-020456, TC-020457, TC-020458, TC-020460, TC-020461, TC-020461 (step 2), TC-020462, TC-020462 (step 2), TC-020463, TC-020464, TC-020465, TC-020466, TC-020466 (step 2), TC-020466 (step 3), TC-020467, TC-020467 (step 2), TC-020468, TC-020468 (step 2), TC-020468 (step 3), TC-020468 (step 4), TC-020469, TC-020469 (step 2), TC-020470, TC-020470 (step 2), TC-020471, TC-020473, TC-020474, TC-020476, TC-020477, TC-020478, TC-020479, TC-020479 (step 2), TC-020480, TC-020480 (step 2), TC-020481, TC-020483, TC-020484, TC-020485, TC-020485 (step 2), TC-020486, TC-020486 (step 2), TC-020487, TC-020488, TC-020495, TC-020496, TC-020497, TC-020497 (step 2), TC-020498, TC-020498 (step 2), TC-020499, TC-020500</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-020335**<br>**Test case IDs:** TC-020335..TC-020336, TC-020338..TC-020340, TC-020342..TC-020343, TC-020347..TC-020351, TC-020353..TC-020365, TC-020368, TC-020370..TC-020371, TC-020376..TC-020377, TC-020379..TC-020381, TC-020383..TC-020384, TC-020388..TC-020391, TC-020393..TC-020403, TC-020405..TC-020406, TC-020408..TC-020410, TC-020412..TC-020414, TC-020416..TC-020417, TC-020421..TC-020424, TC-020426..TC-020437, TC-020439..TC-020440, TC-020442..TC-020444, TC-020446..TC-020448, TC-020450..TC-020451, TC-020455..TC-020458, TC-020460..TC-020471, TC-020473..TC-020474, TC-020476<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-020335** (BR74_TS1_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020336 (BR74_TS1_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-020338 (BR74_TS1_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020339 (BR74_TS1_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-020340 (BR74_TS1_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-020342 (BR74_TS1_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020343 (BR74_TS1_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-020347 (BR74_TS1_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020348 (BR74_TS1_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-020349 (BR74_TS1_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-020350 (BR74_TS1_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-020351 (BR74_TS1_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020353 (BR74_TS1_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-020354 (BR74_TS1_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020355 (BR74_TS1_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020356 (BR74_TS1_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020357 (BR74_TS1_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020358 (BR74_TS1_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-020359 (BR74_TS1_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-020360 (BR74_TS1_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020361 (BR74_TS1_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020362 (BR74_TS1_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020363 (BR74_TS1_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020364 (BR74_TS1_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020365 (BR74_TS1_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020368 (BR74_TS1_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020370 (BR74_TS1_TC27) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020371 (BR74_TS1_TC28) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020376 (BR74_TS2_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020377 (BR74_TS2_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020379 (BR74_TS2_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020380 (BR74_TS2_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020381 (BR74_TS2_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020383 (BR74_TS2_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020384 (BR74_TS2_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020388 (BR74_TS2_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020389 (BR74_TS2_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020390 (BR74_TS2_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020391 (BR74_TS2_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020393 (BR74_TS2_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020394 (BR74_TS2_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020395 (BR74_TS2_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020396 (BR74_TS2_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020397 (BR74_TS2_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020398 (BR74_TS2_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020399 (BR74_TS2_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020400 (BR74_TS2_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020401 (BR74_TS2_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020402 (BR74_TS2_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020403 (BR74_TS2_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020405 (BR74_TS2_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020406 (BR74_TS2_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020408 (BR74_TS2_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020409 (BR74_TS3_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020410 (BR74_TS3_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020412 (BR74_TS3_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020413 (BR74_TS3_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020414 (BR74_TS3_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020416 (BR74_TS3_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020417 (BR74_TS3_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020421 (BR74_TS3_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020422 (BR74_TS3_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020423 (BR74_TS3_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020424 (BR74_TS3_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020426 (BR74_TS3_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-020427 (BR74_TS3_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020428 (BR74_TS3_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020429 (BR74_TS3_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020430 (BR74_TS3_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020431 (BR74_TS3_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020432 (BR74_TS3_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020433 (BR74_TS3_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020434 (BR74_TS3_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020435 (BR74_TS3_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020436 (BR74_TS3_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020437 (BR74_TS3_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020439 (BR74_TS3_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020440 (BR74_TS3_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020442 (BR74_TS3_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020443 (BR74_TS4_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020444 (BR74_TS4_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020446 (BR74_TS4_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020447 (BR74_TS4_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020448 (BR74_TS4_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020450 (BR74_TS4_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020451 (BR74_TS4_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020455 (BR74_TS4_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020456 (BR74_TS4_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020457 (BR74_TS4_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020458 (BR74_TS4_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020460 (BR74_TS4_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020461 (BR74_TS4_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020462 (BR74_TS4_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020463 (BR74_TS4_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020464 (BR74_TS4_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020465 (BR74_TS4_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020466 (BR74_TS4_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020467 (BR74_TS4_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020468 (BR74_TS4_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020469 (BR74_TS4_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020470 (BR74_TS4_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020471 (BR74_TS4_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020473 (BR74_TS4_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020474 (BR74_TS4_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020476 (BR74_TS4_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-020335** (BR74_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020335.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020335.json>))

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
      "AccountNumber": "526274862060452366243724",
      "CardDiscretionaryBlockData": "239793128981502190220654417471722857825600648928603",
      "EncryptedPINBlockData": "1AA82B913911C61A80BBEE8524152D04613B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203351",
      "ApprovalNumber": "6QJKIF",  // ❌ ACTUAL "6QJKIF" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `6QJKIF` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-020335.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020335.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0FRLKD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020394</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0LLFOH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020428</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>27D366</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020393</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2E6EAR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020430</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2GUR1H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020365</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2PKXY3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020469</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2PRCFZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020462</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4GJFN9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020358</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>55A38L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020363</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5H90W6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020396</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5MM5FC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020432 (step 3)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6QJKIF</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-020335, TC-020336, TC-020338, TC-020339, TC-020340, TC-020342, TC-020343, TC-020347, TC-020348, TC-020349, TC-020350, TC-020351, TC-020353, TC-020354, TC-020368, TC-020370, TC-020371</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7BC6GX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020436</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>83MCOH</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-020376, TC-020377, TC-020379, TC-020380, TC-020381, TC-020383, TC-020384, TC-020388, TC-020389, TC-020390, TC-020391, TC-020405, TC-020406, TC-020408</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>91N8DK</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-020443, TC-020444, TC-020446, TC-020447, TC-020448, TC-020450, TC-020451, TC-020455, TC-020456, TC-020457, TC-020458, TC-020460, TC-020473, TC-020474, TC-020476</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9FXMAO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020398 (step 3)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AHA1B2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020359</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AJNVEK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020356</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B5O0LX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020470</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BB203K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020400</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C35BIZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020468</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CAD2R1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020467</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CD8MLQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020357</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CGTFP4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020465</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CO3N7R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020471</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D8ONC1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020435</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EIV8W2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020360</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FGCW8J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020461</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G65Z9H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020433</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G6QBV5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020429</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HFEMRJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020360 (step 3)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ISUHT9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020432</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IZOCDA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020397</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J2E1Q1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020431</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J301JE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020355</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J3N6MT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020463</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KFMJEX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020364</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MMHX1W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020395</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NMRS9O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020399</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NY2RB4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020464</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P61SX3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020437</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PS9ARW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020362</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QBH0ZE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020466</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QPG4ZG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020434</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QYRACJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020402</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RSI5XE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020466 (step 3)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TISNTN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020403</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V8TV5A</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-020409, TC-020410, TC-020412, TC-020413, TC-020414, TC-020416, TC-020417, TC-020421, TC-020422, TC-020423, TC-020424, TC-020426, TC-020439, TC-020440, TC-020442</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WUR2SN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020427</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y8Z79J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020401</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YPR7C7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020361</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZE6MZJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020398</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-020335**<br>**Test case IDs:** TC-020335..TC-020336, TC-020338..TC-020340, TC-020342..TC-020343, TC-020347..TC-020351, TC-020353..TC-020365, TC-020368, TC-020370..TC-020377, TC-020379..TC-020381, TC-020383..TC-020384, TC-020388..TC-020391, TC-020393..TC-020403, TC-020405..TC-020406, TC-020408, TC-020477..TC-020481, TC-020483..TC-020488, TC-020501..TC-020503, TC-020505..TC-020508<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-020335** (BR74_TS1_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020336 (BR74_TS1_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-020338 (BR74_TS1_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020339 (BR74_TS1_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-020340 (BR74_TS1_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-020342 (BR74_TS1_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020343 (BR74_TS1_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-020347 (BR74_TS1_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020348 (BR74_TS1_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-020349 (BR74_TS1_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-020350 (BR74_TS1_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-020351 (BR74_TS1_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020353 (BR74_TS1_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-020354 (BR74_TS1_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020355 (BR74_TS1_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020356 (BR74_TS1_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020357 (BR74_TS1_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020358 (BR74_TS1_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-020359 (BR74_TS1_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-020360 (BR74_TS1_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020361 (BR74_TS1_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020362 (BR74_TS1_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020363 (BR74_TS1_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020364 (BR74_TS1_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020365 (BR74_TS1_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020368 (BR74_TS1_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020370 (BR74_TS1_TC27) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020371 (BR74_TS1_TC28) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020372 (BR74_TS1_TC29) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020373 (BR74_TS1_TC30) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020374 (BR74_TS1_TC31) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020375 (BR74_TS1_TC32) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020376 (BR74_TS2_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020377 (BR74_TS2_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020379 (BR74_TS2_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020380 (BR74_TS2_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020381 (BR74_TS2_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020383 (BR74_TS2_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020384 (BR74_TS2_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020388 (BR74_TS2_TC8) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020389 (BR74_TS2_TC9) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020390 (BR74_TS2_TC10) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020391 (BR74_TS2_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020393 (BR74_TS2_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020394 (BR74_TS2_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020395 (BR74_TS2_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020396 (BR74_TS2_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020397 (BR74_TS2_TC16) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020398 (BR74_TS2_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020399 (BR74_TS2_TC18) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020400 (BR74_TS2_TC19) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020401 (BR74_TS2_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020402 (BR74_TS2_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020403 (BR74_TS2_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020405 (BR74_TS2_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020406 (BR74_TS2_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020408 (BR74_TS2_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020477 (BR74_TS5_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020478 (BR74_TS5_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020479 (BR74_TS5_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020480 (BR74_TS5_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020481 (BR74_TS5_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020483 (BR74_TS6_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020484 (BR74_TS6_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020485 (BR74_TS6_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020486 (BR74_TS6_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020487 (BR74_TS6_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020488 (BR74_TS6_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020501 (BR74_TS9_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020502 (BR74_TS9_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020503 (BR74_TS9_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020505 (BR74_TS10_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020506 (BR74_TS10_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020507 (BR74_TS10_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020508 (BR74_TS10_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-020335** (BR74_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020335.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020335.json>))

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
      "AccountNumber": "526274862060452366243724",
      "CardDiscretionaryBlockData": "239793128981502190220654417471722857825600648928603",  // ❌ ACTUAL "239793128981502190220654417471722857825600648928603" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "1AA82B913911C61A80BBEE8524152D04613B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203351",
      "ApprovalNumber": "6QJKIF",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `239793128981502190220654417471722857825600648928603` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-020335.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020335.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>000402624807515361172420181227284395944894024883938</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020374</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>006975837526372914628925924443562780172615497743558</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020401, TC-020401 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>024403668239006903874651728709136282457044278720168</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020371</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>028188502996746055837846107457647094418778735122861</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020361, TC-020361 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>059177667087941819728868594067780509386133459815237</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020363, TC-020363 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>071244110360205623514665202519250724708610063526313</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020477</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>080676848038067611413879109726815263596316129446559</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020394, TC-020394 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>084627832556911045000639436529600140306920158637966</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-020362, TC-020362 (step 2), TC-020362 (step 3), TC-020362 (step 4)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>092237424350208725589171571887366197535659606579828</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-020376, TC-020379, TC-020380, TC-020381, TC-020383, TC-020384, TC-020388, TC-020389, TC-020390, TC-020405, TC-020406, TC-020408</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>099176110690960060141304431006136346835294917019186</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020351</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>115675167409305130168271891207997540769302353764833</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020364, TC-020364 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>123085119660177980830206182691106100525313001706234</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020398, TC-020398 (step 2), TC-020398 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>133529846329455536763640107921733898109473421642488</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020355, TC-020355 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>140987048796143614320302697309490398173797102299883</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020501</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>186399104521807654087428033853168770903762148227799</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020372</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>188423441637467179705877797650231695510728421846915</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020359 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>212541837382048042127883081351420486357017675817796</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020507</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>216709026886655043020762736504740392100723968705653</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020357, TC-020357 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>239793128981502190220654417471722857825600648928603</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-020335, TC-020338, TC-020339, TC-020340, TC-020342, TC-020343, TC-020347, TC-020348, TC-020349, TC-020350, TC-020353, TC-020354, TC-020368, TC-020370</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>294411984057377748637321015752965719724575708209936</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020486, TC-020486 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>295219012444966024787254240596211665244186753674924</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020391</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>297924742424939447526104577590277000405073591084052</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020484</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>301835274420569081789066921352821774502957118262880</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020358, TC-020358 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>344826393962079999938365429090135206678629261352247</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020505, TC-020508</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>350071722775113741006824377102207275158533230308652</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020356, TC-020356 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>369645624506989644934102822929534851129845291091113</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020359</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>422660684742390865884911267190062274508614092187598</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020397</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>422842664521424748385874137662239539613428219964843</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020485, TC-020485 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>430252080450081928440308643009856406927578254783225</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020481</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>456328281714717034939123702236869963096405600022121</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020402, TC-020402 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>461018679172118971747171141265473142072856170559996</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020487</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>495197795369263423030608980038661191288841445247381</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020503</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>538501667665013003814586492004130301127989533003329</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020373</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>555139407862810480150199279161337542865181676991181</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020365</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>570132148301710838706279159600141405225041815874909</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020336</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>602477835839558682020398469872552324182611745248320</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020478</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>665606972090703290402469522062420001157178347605303</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020375</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>764997578636420023528675148664868692464592460902570</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-020400, TC-020400 (step 2), TC-020400 (step 3), TC-020400 (step 4)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>766364007811520556229297001860149702036522168275717</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020506</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>808271978364230377738761145941995347564158861979121</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020397 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>811835345414281504708072924055868970844755315779628</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020480, TC-020480 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>812109244032078467207148608101230802091714153030210</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020403</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>822397764761730873960668917494863198539128749188960</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020396, TC-020396 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>854216081415034392171421305773909479250132831664398</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020502</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>882049963378602227751134604128541034206911142294331</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020360, TC-020360 (step 2), TC-020360 (step 3)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>904344772298397183506657983052829886095457684150871</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020479, TC-020479 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>913451979298740358102268438803661308981845223546283</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020393, TC-020393 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>918971065969533264214343925353307275653430735929650</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020399, TC-020399 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>950286641255337550933573838807251413003676538027587</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020395, TC-020395 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>976375012895285744288541741883546942356292766063254</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020377</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>994808363122987904912315956625934625235874502484569</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020483, TC-020488</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-020363**<br>**Test case IDs:** TC-020363..TC-020365, TC-020401..TC-020403, TC-020435..TC-020437, TC-020469..TC-020471, TC-020480..TC-020481, TC-020486..TC-020487, TC-020492..TC-020493, TC-020498..TC-020499, TC-020503, TC-020507, TC-020511, TC-020515<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-020363** (BR74_TS1_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020364 (BR74_TS1_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020365 (BR74_TS1_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020401 (BR74_TS2_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020402 (BR74_TS2_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020403 (BR74_TS2_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020435 (BR74_TS3_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020436 (BR74_TS3_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020437 (BR74_TS3_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020469 (BR74_TS4_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020470 (BR74_TS4_TC22) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020471 (BR74_TS4_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020480 (BR74_TS5_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020481 (BR74_TS5_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020486 (BR74_TS6_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020487 (BR74_TS6_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020492 (BR74_TS7_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020493 (BR74_TS7_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020498 (BR74_TS8_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020499 (BR74_TS8_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020503 (BR74_TS9_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020507 (BR74_TS10_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020511 (BR74_TS11_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020515 (BR74_TS12_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-020363** (BR74_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020363.step1.purchase.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020363.step1.purchase.json>))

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
      "AccountNumber": "520520049500794516758495",
      "CardDiscretionaryBlockData": "059177667087941819728868594067780509386133459815237",
      "EncryptedPINBlockData": "63B72B54C6DC4FB1BEE54EC89A43B6BC899E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203631",
      "ApprovalNumber": "55A38L",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-020363.step2.reversal.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020363.step2.reversal.json>))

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
      "AccountNumber": "520520049500794516758495",
      "CardDiscretionaryBlockData": "059177667087941819728868594067780509386133459815237",
      "EncryptedPINBlockData": "1917678C179B87AA9E242B4BCCC03E59A421",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203631",
      "ApprovalNumber": "7E57MO",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-020363.step3.totals.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020363.step3.totals.json>))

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
      "HardwareVersion": "4RJ1I8UH",
      "SoftwareVersion": "ALQAAJ4O",
      "FirmwareVersion": "MMZFHRAI",
      "SequenceNumber": "203632",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-020363.step3.totals.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020363.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-020363 (step 3), TC-020364 (step 3), TC-020365 (step 2), TC-020401 (step 3), TC-020402 (step 3), TC-020403 (step 2), TC-020435 (step 3), TC-020436 (step 3), TC-020437 (step 2), TC-020469 (step 3), TC-020470 (step 3), TC-020471 (step 2), TC-020480 (step 3), TC-020481 (step 2), TC-020486 (step 3), TC-020487 (step 2), TC-020492 (step 3), TC-020493 (step 2), TC-020498 (step 3), TC-020499 (step 2), TC-020503 (step 2), TC-020507 (step 2), TC-020511 (step 2), TC-020515 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020351**<br>**Test case IDs:** TC-020351, TC-020391, TC-020424, TC-020458<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020351** (BR74_TS1_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020391 (BR74_TS2_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020424 (BR74_TS3_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020458 (BR74_TS4_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-020351** (BR74_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020351.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020351.json>))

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
      "AccountNumber": "734553982353711650892774",
      "CardDiscretionaryBlockData": "099176110690960060141304431006136346835294917019186",
      "EncryptedPINBlockData": "A5768FF4251FC5659E9441EE71055CCD6DBC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203511",
      "ApprovalNumber": "6QJKIF",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "0236973498",
      "WICDiscountAmount": "0000000000000000000000000000000062568610",  // ❌ ACTUAL "0000000000000000000000000000000062568610" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "DK8UTFMTMFKIFQTBPBJGE1WNDD713XMFR9PS5QWB7NEBIVB6SUZ1DD9AP4JO9RRFC80WI1YRA1VCKDUS79F6SPUU0EL8TVFEP9U3LSO9303NNRMCKCS6PNJ14VCA034E716X28S3T0WAXZ4DYZEIU5SML1OMJU4NBCYR7TJ6TER1NOBHPLACEQ0YXCQFTX8EMPD07DDMWNLYXW0J4JZNVQAS2S81NP9YMRV8LOO7YEMRNZ22IL3V41R4DOHAKRT7F9CAZX5YX9TY1R5BBDKRORHN9ZOXQJDNQOWA13Q7A8ETCZK8QGSQWR3BMMGPGYEMLAWHOPV8OUCNWYK11Z10GJT6NM6YP9LLBB88QI16D3CWYH0KNRCB4D03PHU9118UXT65REWZBSW8Q27ZCLYBNXPPL7P2FM88O0O5Z93XTTOMKE905ADW76UMUO14PM9O3HON2A3S47622V9HVPE2MJMOGY5LFC2AV77SO5W0PGS2NXOB1VYRPIHA3I043K85RGNL5648OP1WNZRGH5CY2SBLV3KKCXHOA6AB9GS3U6WI2YJE2F4428ZH0M2H0YQUVQ3EUALOKNVUJTJ0NBDVJ1EE9ZM2Y1NPOTH9H4WN05RN0MMSQFZSWMUEW72HG68LHQYTLLUOWRSYPBFO9GVVCJ9USBUW0LAYDAL5K4GGTFNWCR5NYMCVSGMUW9JFBP463D2ALTEDG5DI4BTKON0VDQCLJUP42QV0UGQS4V3RACFHMZL1K2K2CPB9DRZUOB0ZMYXFV45X394O2AXX6U9CTQWDTXUN4BYQNMZVZXST9EY4H0SHJOSR42ZGJGPAQG0NAHAT5Y7NA3JYOJUPRFWOXTM8T7G96DKCCJXSA2BDLK75WUB0S2S8OVVCELSEYD2MR7A1UHUAD88BOTY3D625733L50W7OU0Y6LSK5AFN9C0KV5BPGVLAEQKBGM8Y3ZNXHUAJCOZ4379C9QDMV3TCMFAIG4DMPPRG2P908JAQ29Q1591AIJ4XLOCB54VQXKS0126CTRP9850NTMW1ND4MYJ00CYMY0D1JDYBSTALN1FGT62DCM9AWO7HHA3YJRZKS3NHO97NEOK9D9NACXBINB1SX5FPN6R4DMA489Q2T6X3ZXMYE9X2XC9H72E0NGCW9FB8MXFTTQMVALSX6XSRV7YJHMS03AAD09ILZ7BKVDICQC53ORX6C8HV8112WJ4GVBY5FC0NM8URKV54C35GB8XCCIYEZZY7C7K1DKWQHZKOWDVAE9VLNKJKUTM9COYYVJNEV8QBY77BQVFJ40DN18BWWEHYA18FX6PW5AFIKAOKQSVDFFRV28R0K6YHR4LGWSO1NY0Y6B7EQ42PG20RPLEO9BKGMX6KLCDXZKKENF27KQKUTWRLH8Q8M8Q3Y6ETWLEDKT0FZREAVG06F0CA3N2976JY8CR48ZX5G6GBUD5CU8ZKVZIN3F3I2SD0N57Q41APRGF9UKXQD8S5JBWLI8BDXVEVXF8XI1JNC9F2DGBHHMCCWFUZQ5VCKOAGDAKTB5SRTE6HRW1B2AV5SZ1TJP4G5J2LTWOJG90TE9QMF3ADV27DBLNKQWP9V6WELU0AZ8JBKW8M1EA3OKWCVDLYGG21Y75F1LI24OSJATWF3O1DMVTYI5ITGVELR4YLRHQRL483XB3RLWL5397MF9DEVRCSAV38A7IZ4NDNBLJC9HYGU8XOFL2L5BGSDRLU353MZ2DZQD9BPUR7J0ILOY242KD9HI67E8DG6DM59N9GJMP4XOZ0QESTTYAXIO46A13J1K48CBIZNDKF704SWTHBBFZIDST7TYQ5INLTL1C3RVCY3O82CJ68MLLCG7329U79ICLML2ZRGEUJ36X4KG5QXG6UHKC47980IXHK6UU5BE7EY0UZ8WZHW55BUKYLK1AAO983YNIG8SM641TSA27YRSF3SNZQEGC0N63DULK0YIUQYTS2ACOLENHA3DM68BMEIIS2B2HP1AVC40QUYYDIJX1O7T8B7RDU3CLFNS1RW148NCY2TI2REU9DSFNQMGPABBBKAVRU3M1FRIVSFTWXE7XBMB3LDCCW5RNYXCNPBIARY7CAE1K25N0X01R62B3MUACW9Y8DQEJ1JHBDKUZQ7AVML5Y42STF8J2819Z84984Z3ISXCCK443YQEC55E19AV4JVR5BN8MHASOMQMEWBHDEZ7IIBB0A2J8GIJ3AFMAC3OHDEDKCW413NSRRXP6C9Z8ON5P0ZYW6S9V9DKMY6T0TET1AR8GGFDUXNULLR6VKX54S4X2Y41O6FC8CMSYWMU3MEJCQIZEWRSFJ8ZKFHJNV3GN0X1CYTW65PZK4JOOIV2C7ZGG8569XDDALQ2MM5KY7TNGNUNIE4GKYIUYCY9ODL74TCVFKDBW8DRQ725U5XUJB9YCVSF4D8RCJCPDQBTCWEQ0WZJ1CT3JUCO9S8GA0B7TPJC1QQXRA1DDHQZ3FGSDW7PKAZSSNWWAS8TWM1EMA3IGLQPBMQOP9PQ1XUWUT0EK6KOGOZI4H4FVIWURH2VQ92KUKDQHDIRIT0QSHRKZ22GHH5FL2QUQSRZ07PZI6P7FENH60SF9CGSQGKECKXK396J68F9WHZJ6WBYNLI9QJ1JD8BWCG8S7REGPVEKDD9UKSCBTVC7XXJ050W8QAIU200GW60YXCAUTXBD6S1U08DHCSLV30X4CMJ2EHM9B2KDYX0QXHH8QVB6KH177CKWO8ON6J85Y2DN6OBI5S44LAZ6VMH43BFVEOXKM9ICF5IB2KCM6ENRH082AY4VVV707H68KJ2EBH5CMX6B0D8IYVMZ7K8IB8SEX77F5TL4FJ2T3N57HYUCKY60EYBR8420EJHIIV5NMW7B59CODV752BP6DVOOO7T63XAJJRX3JLWC9ZNRNNCVVKQV0M2WWJSRF54BXQJIJ0ACD6XVA6CVD9N5988DIEDIH1UYPD6701WZ9HNAENSBF5ZQ4IA8TVLWLQ4PWDMOCMIB",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000062568610` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-020351.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020351.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000004619778</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020391</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000018306074</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020424</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000030542795</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020458</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000062568610</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020351</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020351**<br>**Test case IDs:** TC-020351, TC-020391, TC-020424, TC-020458<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020351** (BR74_TS1_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020391 (BR74_TS2_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020424 (BR74_TS3_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020458 (BR74_TS4_TC11) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-020351** (BR74_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020351.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020351.json>))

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
      "AccountNumber": "734553982353711650892774",
      "CardDiscretionaryBlockData": "099176110690960060141304431006136346835294917019186",
      "EncryptedPINBlockData": "A5768FF4251FC5659E9441EE71055CCD6DBC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203511",
      "ApprovalNumber": "6QJKIF",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "0236973498",
      "WICDiscountAmount": "0000000000000000000000000000000062568610",
      "WICProductData": "DK8UTFMTMFKIFQTBPBJGE1WNDD713XMFR9PS5QWB7NEBIVB6SUZ1DD9AP4JO9RRFC80WI1YRA1VCKDUS79F6SPUU0EL8TVFEP9U3LSO9303NNRMCKCS6PNJ14VCA034E716X28S3T0WAXZ4DYZEIU5SML1OMJU4NBCYR7TJ6TER1NOBHPLACEQ0YXCQFTX8EMPD07DDMWNLYXW0J4JZNVQAS2S81NP9YMRV8LOO7YEMRNZ22IL3V41R4DOHAKRT7F9CAZX5YX9TY1R5BBDKRORHN9ZOXQJDNQOWA13Q7A8ETCZK8QGSQWR3BMMGPGYEMLAWHOPV8OUCNWYK11Z10GJT6NM6YP9LLBB88QI16D3CWYH0KNRCB4D03PHU9118UXT65REWZBSW8Q27ZCLYBNXPPL7P2FM88O0O5Z93XTTOMKE905ADW76UMUO14PM9O3HON2A3S47622V9HVPE2MJMOGY5LFC2AV77SO5W0PGS2NXOB1VYRPIHA3I043K85RGNL5648OP1WNZRGH5CY2SBLV3KKCXHOA6AB9GS3U6WI2YJE2F4428ZH0M2H0YQUVQ3EUALOKNVUJTJ0NBDVJ1EE9ZM2Y1NPOTH9H4WN05RN0MMSQFZSWMUEW72HG68LHQYTLLUOWRSYPBFO9GVVCJ9USBUW0LAYDAL5K4GGTFNWCR5NYMCVSGMUW9JFBP463D2ALTEDG5DI4BTKON0VDQCLJUP42QV0UGQS4V3RACFHMZL1K2K2CPB9DRZUOB0ZMYXFV45X394O2AXX6U9CTQWDTXUN4BYQNMZVZXST9EY4H0SHJOSR42ZGJGPAQG0NAHAT5Y7NA3JYOJUPRFWOXTM8T7G96DKCCJXSA2BDLK75WUB0S2S8OVVCELSEYD2MR7A1UHUAD88BOTY3D625733L50W7OU0Y6LSK5AFN9C0KV5BPGVLAEQKBGM8Y3ZNXHUAJCOZ4379C9QDMV3TCMFAIG4DMPPRG2P908JAQ29Q1591AIJ4XLOCB54VQXKS0126CTRP9850NTMW1ND4MYJ00CYMY0D1JDYBSTALN1FGT62DCM9AWO7HHA3YJRZKS3NHO97NEOK9D9NACXBINB1SX5FPN6R4DMA489Q2T6X3ZXMYE9X2XC9H72E0NGCW9FB8MXFTTQMVALSX6XSRV7YJHMS03AAD09ILZ7BKVDICQC53ORX6C8HV8112WJ4GVBY5FC0NM8URKV54C35GB8XCCIYEZZY7C7K1DKWQHZKOWDVAE9VLNKJKUTM9COYYVJNEV8QBY77BQVFJ40DN18BWWEHYA18FX6PW5AFIKAOKQSVDFFRV28R0K6YHR4LGWSO1NY0Y6B7EQ42PG20RPLEO9BKGMX6KLCDXZKKENF27KQKUTWRLH8Q8M8Q3Y6ETWLEDKT0FZREAVG06F0CA3N2976JY8CR48ZX5G6GBUD5CU8ZKVZIN3F3I2SD0N57Q41APRGF9UKXQD8S5JBWLI8BDXVEVXF8XI1JNC9F2DGBHHMCCWFUZQ5VCKOAGDAKTB5SRTE6HRW1B2AV5SZ1TJP4G5J2LTWOJG90TE9QMF3ADV27DBLNKQWP9V6WELU0AZ8JBKW8M1EA3OKWCVDLYGG21Y75F1LI24OSJATWF3O1DMVTYI5ITGVELR4YLRHQRL483XB3RLWL5397MF9DEVRCSAV38A7IZ4NDNBLJC9HYGU8XOFL2L5BGSDRLU353MZ2DZQD9BPUR7J0ILOY242KD9HI67E8DG6DM59N9GJMP4XOZ0QESTTYAXIO46A13J1K48CBIZNDKF704SWTHBBFZIDST7TYQ5INLTL1C3RVCY3O82CJ68MLLCG7329U79ICLML2ZRGEUJ36X4KG5QXG6UHKC47980IXHK6UU5BE7EY0UZ8WZHW55BUKYLK1AAO983YNIG8SM641TSA27YRSF3SNZQEGC0N63DULK0YIUQYTS2ACOLENHA3DM68BMEIIS2B2HP1AVC40QUYYDIJX1O7T8B7RDU3CLFNS1RW148NCY2TI2REU9DSFNQMGPABBBKAVRU3M1FRIVSFTWXE7XBMB3LDCCW5RNYXCNPBIARY7CAE1K25N0X01R62B3MUACW9Y8DQEJ1JHBDKUZQ7AVML5Y42STF8J2819Z84984Z3ISXCCK443YQEC55E19AV4JVR5BN8MHASOMQMEWBHDEZ7IIBB0A2J8GIJ3AFMAC3OHDEDKCW413NSRRXP6C9Z8ON5P0ZYW6S9V9DKMY6T0TET1AR8GGFDUXNULLR6VKX54S4X2Y41O6FC8CMSYWMU3MEJCQIZEWRSFJ8ZKFHJNV3GN0X1CYTW65PZK4JOOIV2C7ZGG8569XDDALQ2MM5KY7TNGNUNIE4GKYIUYCY9ODL74TCVFKDBW8DRQ725U5XUJB9YCVSF4D8RCJCPDQBTCWEQ0WZJ1CT3JUCO9S8GA0B7TPJC1QQXRA1DDHQZ3FGSDW7PKAZSSNWWAS8TWM1EMA3IGLQPBMQOP9PQ1XUWUT0EK6KOGOZI4H4FVIWURH2VQ92KUKDQHDIRIT0QSHRKZ22GHH5FL2QUQSRZ07PZI6P7FENH60SF9CGSQGKECKXK396J68F9WHZJ6WBYNLI9QJ1JD8BWCG8S7REGPVEKDD9UKSCBTVC7XXJ050W8QAIU200GW60YXCAUTXBD6S1U08DHCSLV30X4CMJ2EHM9B2KDYX0QXHH8QVB6KH177CKWO8ON6J85Y2DN6OBI5S44LAZ6VMH43BFVEOXKM9ICF5IB2KCM6ENRH082AY4VVV707H68KJ2EBH5CMX6B0D8IYVMZ7K8IB8SEX77F5TL4FJ2T3N57HYUCKY60EYBR8420EJHIIV5NMW7B59CODV752BP6DVOOO7T63XAJJRX3JLWC9ZNRNNCVVKQV0M2WWJSRF54BXQJIJ0ACD6XVA6CVD9N5988DIEDIH1UYPD6701WZ9HNAENSBF5ZQ4IA8TVLWLQ4PWDMOCMIB",  // ❌ ACTUAL "DK8UTFMTMFKIFQTBPBJGE1WNDD713XMFR9PS5QWB7NEBIVB6SUZ1DD9AP4JO9RRFC80WI1YRA1VCKDUS79F6SPUU0EL8TVFEP9U3LSO9303NNRMCKCS6PNJ14VCA034E716X28S3T0WAXZ4DYZEIU5SML1OMJU4NBCYR7TJ6TER1NOBHPLACEQ0YXCQFTX8EMPD07DDMWNLYXW0J4JZNVQAS2S81NP9YMRV8LOO7YEMRNZ22IL3V41R4DOHAKRT7F9CAZX5YX9TY1R5BBDKRORHN9ZOXQJDNQOWA13Q7A8ETCZK8QGSQWR3BMMGPGYEMLAWHOPV8OUCNWYK11Z10GJT6NM6YP9LLBB88QI16D3CWYH0KNRCB4D03PHU9118UXT65REWZBSW8Q27ZCLYBNXPPL7P2FM88O0O5Z93XTTOMKE905ADW76UMUO14PM9O3HON2A3S47622V9HVPE2MJMOGY5LFC2AV77SO5W0PGS2NXOB1VYRPIHA3I043K85RGNL5648OP1WNZRGH5CY2SBLV3KKCXHOA6AB9GS3U6WI2YJE2F4428ZH0M2H0YQUVQ3EUALOKNVUJTJ0NBDVJ1EE9ZM2Y1NPOTH9H4WN05RN0MMSQFZSWMUEW72HG68LHQYTLLUOWRSYPBFO9GVVCJ9USBUW0LAYDAL5K4GGTFNWCR5NYMCVSGMUW9JFBP463D2ALTEDG5DI4BTKON0VDQCLJUP42QV0UGQS4V3RACFHMZL1K2K2CPB9DRZUOB0ZMYXFV45X394O2AXX6U9CTQWDTXUN4BYQNMZVZXST9EY4H0SHJOSR42ZGJGPAQG0NAHAT5Y7NA3JYOJUPRFWOXTM8T7G96DKCCJXSA2BDLK75WUB0S2S8OVVCELSEYD2MR7A1UHUAD88BOTY3D625733L50W7OU0Y6LSK5AFN9C0KV5BPGVLAEQKBGM8Y3ZNXHUAJCOZ4379C9QDMV3TCMFAIG4DMPPRG2P908JAQ29Q1591AIJ4XLOCB54VQXKS0126CTRP9850NTMW1ND4MYJ00CYMY0D1JDYBSTALN1FGT62DCM9AWO7HHA3YJRZKS3NHO97NEOK9D9NACXBINB1SX5FPN6R4DMA489Q2T6X3ZXMYE9X2XC9H72E0NGCW9FB8MXFTTQMVALSX6XSRV7YJHMS03AAD09ILZ7BKVDICQC53ORX6C8HV8112WJ4GVBY5FC0NM8URKV54C35GB8XCCIYEZZY7C7K1DKWQHZKOWDVAE9VLNKJKUTM9COYYVJNEV8QBY77BQVFJ40DN18BWWEHYA18FX6PW5AFIKAOKQSVDFFRV28R0K6YHR4LGWSO1NY0Y6B7EQ42PG20RPLEO9BKGMX6KLCDXZKKENF27KQKUTWRLH8Q8M8Q3Y6ETWLEDKT0FZREAVG06F0CA3N2976JY8CR48ZX5G6GBUD5CU8ZKVZIN3F3I2SD0N57Q41APRGF9UKXQD8S5JBWLI8BDXVEVXF8XI1JNC9F2DGBHHMCCWFUZQ5VCKOAGDAKTB5SRTE6HRW1B2AV5SZ1TJP4G5J2LTWOJG90TE9QMF3ADV27DBLNKQWP9V6WELU0AZ8JBKW8M1EA3OKWCVDLYGG21Y75F1LI24OSJATWF3O1DMVTYI5ITGVELR4YLRHQRL483XB3RLWL5397MF9DEVRCSAV38A7IZ4NDNBLJC9HYGU8XOFL2L5BGSDRLU353MZ2DZQD9BPUR7J0ILOY242KD9HI67E8DG6DM59N9GJMP4XOZ0QESTTYAXIO46A13J1K48CBIZNDKF704SWTHBBFZIDST7TYQ5INLTL1C3RVCY3O82CJ68MLLCG7329U79ICLML2ZRGEUJ36X4KG5QXG6UHKC47980IXHK6UU5BE7EY0UZ8WZHW55BUKYLK1AAO983YNIG8SM641TSA27YRSF3SNZQEGC0N63DULK0YIUQYTS2ACOLENHA3DM68BMEIIS2B2HP1AVC40QUYYDIJX1O7T8B7RDU3CLFNS1RW148NCY2TI2REU9DSFNQMGPABBBKAVRU3M1FRIVSFTWXE7XBMB3LDCCW5RNYXCNPBIARY7CAE1K25N0X01R62B3MUACW9Y8DQEJ1JHBDKUZQ7AVML5Y42STF8J2819Z84984Z3ISXCCK443YQEC55E19AV4JVR5BN8MHASOMQMEWBHDEZ7IIBB0A2J8GIJ3AFMAC3OHDEDKCW413NSRRXP6C9Z8ON5P0ZYW6S9V9DKMY6T0TET1AR8GGFDUXNULLR6VKX54S4X2Y41O6FC8CMSYWMU3MEJCQIZEWRSFJ8ZKFHJNV3GN0X1CYTW65PZK4JOOIV2C7ZGG8569XDDALQ2MM5KY7TNGNUNIE4GKYIUYCY9ODL74TCVFKDBW8DRQ725U5XUJB9YCVSF4D8RCJCPDQBTCWEQ0WZJ1CT3JUCO9S8GA0B7TPJC1QQXRA1DDHQZ3FGSDW7PKAZSSNWWAS8TWM1EMA3IGLQPBMQOP9PQ1XUWUT0EK6KOGOZI4H4FVIWURH2VQ92KUKDQHDIRIT0QSHRKZ22GHH5FL2QUQSRZ07PZI6P7FENH60SF9CGSQGKECKXK396J68F9WHZJ6WBYNLI9QJ1JD8BWCG8S7REGPVEKDD9UKSCBTVC7XXJ050W8QAIU200GW60YXCAUTXBD6S1U08DHCSLV30X4CMJ2EHM9B2KDYX0QXHH8QVB6KH177CKWO8ON6J85Y2DN6OBI5S44LAZ6VMH43BFVEOXKM9ICF5IB2KCM6ENRH082AY4VVV707H68KJ2EBH5CMX6B0D8IYVMZ7K8IB8SEX77F5TL4FJ2T3N57HYUCKY60EYBR8420EJHIIV5NMW7B59CODV752BP6DVOOO7T63XAJJRX3JLWC9ZNRNNCVVKQV0M2WWJSRF54BXQJIJ0ACD6XVA6CVD9N5988DIEDIH1UYPD6701WZ9HNAENSBF5ZQ4IA8TVLWLQ4PWDMOCMIB" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `DK8UTFMTMFKIFQTBPBJGE1WNDD713XMFR9PS5QWB7NEBIVB6SUZ1DD9AP4JO9RRFC80WI1YRA1VCKDUS79F6SPUU0EL8TVFEP9U3LSO9303NNRMCKCS6PNJ14VCA034E716X28S3T0WAXZ4DYZEIU5SML1OMJU4NBCYR7TJ6TER1NOBHPLACEQ0YXCQFTX8EMPD07DDMWNLYXW0J4JZNVQAS2S81NP9YMRV8LOO7YEMRNZ22IL3V41R4DOHAKRT7F9CAZX5YX9TY1R5BBDKRORHN9ZOXQJDNQOWA13Q7A8ETCZK8QGSQWR3BMMGPGYEMLAWHOPV8OUCNWYK11Z10GJT6NM6YP9LLBB88QI16D3CWYH0KNRCB4D03PHU9118UXT65REWZBSW8Q27ZCLYBNXPPL7P2FM88O0O5Z93XTTOMKE905ADW76UMUO14PM9O3HON2A3S47622V9HVPE2MJMOGY5LFC2AV77SO5W0PGS2NXOB1VYRPIHA3I043K85RGNL5648OP1WNZRGH5CY2SBLV3KKCXHOA6AB9GS3U6WI2YJE2F4428ZH0M2H0YQUVQ3EUALOKNVUJTJ0NBDVJ1EE9ZM2Y1NPOTH9H4WN05RN0MMSQFZSWMUEW72HG68LHQYTLLUOWRSYPBFO9GVVCJ9USBUW0LAYDAL5K4GGTFNWCR5NYMCVSGMUW9JFBP463D2ALTEDG5DI4BTKON0VDQCLJUP42QV0UGQS4V3RACFHMZL1K2K2CPB9DRZUOB0ZMYXFV45X394O2AXX6U9CTQWDTXUN4BYQNMZVZXST9EY4H0SHJOSR42ZGJGPAQG0NAHAT5Y7NA3JYOJUPRFWOXTM8T7G96DKCCJXSA2BDLK75WUB0S2S8OVVCELSEYD2MR7A1UHUAD88BOTY3D625733L50W7OU0Y6LSK5AFN9C0KV5BPGVLAEQKBGM8Y3ZNXHUAJCOZ4379C9QDMV3TCMFAIG4DMPPRG2P908JAQ29Q1591AIJ4XLOCB54VQXKS0126CTRP9850NTMW1ND4MYJ00CYMY0D1JDYBSTALN1FGT62DCM9AWO7HHA3YJRZKS3NHO97NEOK9D9NACXBINB1SX5FPN6R4DMA489Q2T6X3ZXMYE9X2XC9H72E0NGCW9FB8MXFTTQMVALSX6XSRV7YJHMS03AAD09ILZ7BKVDICQC53ORX6C8HV8112WJ4GVBY5FC0NM8URKV54C35GB8XCCIYEZZY7C7K1DKWQHZKOWDVAE9VLNKJKUTM9COYYVJNEV8QBY77BQVFJ40DN18BWWEHYA18FX6PW5AFIKAOKQSVDFFRV28R0K6YHR4LGWSO1NY0Y6B7EQ42PG20RPLEO9BKGMX6KLCDXZKKENF27KQKUTWRLH8Q8M8Q3Y6ETWLEDKT0FZREAVG06F0CA3N2976JY8CR48ZX5G6GBUD5CU8ZKVZIN3F3I2SD0N57Q41APRGF9UKXQD8S5JBWLI8BDXVEVXF8XI1JNC9F2DGBHHMCCWFUZQ5VCKOAGDAKTB5SRTE6HRW1B2AV5SZ1TJP4G5J2LTWOJG90TE9QMF3ADV27DBLNKQWP9V6WELU0AZ8JBKW8M1EA3OKWCVDLYGG21Y75F1LI24OSJATWF3O1DMVTYI5ITGVELR4YLRHQRL483XB3RLWL5397MF9DEVRCSAV38A7IZ4NDNBLJC9HYGU8XOFL2L5BGSDRLU353MZ2DZQD9BPUR7J0ILOY242KD9HI67E8DG6DM59N9GJMP4XOZ0QESTTYAXIO46A13J1K48CBIZNDKF704SWTHBBFZIDST7TYQ5INLTL1C3RVCY3O82CJ68MLLCG7329U79ICLML2ZRGEUJ36X4KG5QXG6UHKC47980IXHK6UU5BE7EY0UZ8WZHW55BUKYLK1AAO983YNIG8SM641TSA27YRSF3SNZQEGC0N63DULK0YIUQYTS2ACOLENHA3DM68BMEIIS2B2HP1AVC40QUYYDIJX1O7T8B7RDU3CLFNS1RW148NCY2TI2REU9DSFNQMGPABBBKAVRU3M1FRIVSFTWXE7XBMB3LDCCW5RNYXCNPBIARY7CAE1K25N0X01R62B3MUACW9Y8DQEJ1JHBDKUZQ7AVML5Y42STF8J2819Z84984Z3ISXCCK443YQEC55E19AV4JVR5BN8MHASOMQMEWBHDEZ7IIBB0A2J8GIJ3AFMAC3OHDEDKCW413NSRRXP6C9Z8ON5P0ZYW6S9V9DKMY6T0TET1AR8GGFDUXNULLR6VKX54S4X2Y41O6FC8CMSYWMU3MEJCQIZEWRSFJ8ZKFHJNV3GN0X1CYTW65PZK4JOOIV2C7ZGG8569XDDALQ2MM5KY7TNGNUNIE4GKYIUYCY9ODL74TCVFKDBW8DRQ725U5XUJB9YCVSF4D8RCJCPDQBTCWEQ0WZJ1CT3JUCO9S8GA0B7TPJC1QQXRA1DDHQZ3FGSDW7PKAZSSNWWAS8TWM1EMA3IGLQPBMQOP9PQ1XUWUT0EK6KOGOZI4H4FVIWURH2VQ92KUKDQHDIRIT0QSHRKZ22GHH5FL2QUQSRZ07PZI6P7FENH60SF9CGSQGKECKXK396J68F9WHZJ6WBYNLI9QJ1JD8BWCG8S7REGPVEKDD9UKSCBTVC7XXJ050W8QAIU200GW60YXCAUTXBD6S1U08DHCSLV30X4CMJ2EHM9B2KDYX0QXHH8QVB6KH177CKWO8ON6J85Y2DN6OBI5S44LAZ6VMH43BFVEOXKM9ICF5IB2KCM6ENRH082AY4VVV707H68KJ2EBH5CMX6B0D8IYVMZ7K8IB8SEX77F5TL4FJ2T3N57HYUCKY60EYBR8420EJHIIV5NMW7B59CODV752BP6DVOOO7T63XAJJRX3JLWC9ZNRNNCVVKQV0M2WWJSRF54BXQJIJ0ACD6XVA6CVD9N5988DIEDIH1UYPD6701WZ9HNAENSBF5ZQ4IA8TVLWLQ4PWDMOCMIB` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'DK8U'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-020351.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020351.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>6UP6D668KRRFTATXDUMAQGVJM25Z8RGQKUEUOK3BY9GDP24B2G6Z7CMHXWO5L7N51HSX791IZOBCIMJ2DWT0G1RVMOKVULUAXG3HW2WS8NRDK8ENUNJ2UBI5F6I8DXLX5JVDAQAEDHF8WPJRQHD3HBB5ONCRH0SAQBXHPLVFSEL1BVX6VYNQPRQP4URE8K1JSRZB6VIBUCK3KDND9ZEAWSJY0XN8XFX1SJJ3888YMZWR5671XB8I78RQOOQTFRH8YTTZ5ERO104WNWQFX9ODS27DA1QT2PWJNIX2CWV1765Y2P1GUHGG3R5X93VAPUYW301ED329EVDYM8WQ7AY226SC1KXN5SPE0Q9HQLIO2V06GNVTHPBRBTSP3X89THRCFOOHDD4IZZDKNT3DAAS4BAD6IZZ7B2MZVUUXF4P3WQK9WYFVQIVRQMP24R5Z8JIL6QU8UPEBF75ZZOS4B2MYJUL9F7GRR1F0L1H1KEZLC2AU3DTIIFBUL0J72BAHN75K8FUBHZELMVX39BX9XVK5A7D4P9CRF6L1RC9RBKBZPBP1V1V91MR53FSY4TKHKHWEAX28F0PMURA4QCLB3XN70AHJBSIABS8V6G8OK9QIL82JHYGVQR2GX1F4WP3WFVOGSJ9V0QPFPI91EDXNSWUMZHKH59CVK7FSNE5B3LF35GDSMKZY9QI2MBD0TZHEU6A4ZRXGQZP686LEQ6B4G4CBKWJGDDL2ZQCJKQJNI8IA0EH7A3HRAJ6HYUCIP43CRA2Z6N38VJ474UZWN0PE2OW5O1FBSKKA41W0F2VYS8P90P9V3SQMVCFB403CA1TDKFLN5T2YS5NEQ2W665HORBI39ZKWW680BMMUMK8U2DFXTMCUMDP8YKFYJTKA141Z8MYFQSQIXK23AO5VLALMDN4JJWVFM3R9FFVVPGG6JXBEKNL3IZHWENEA6EG7KAJ3CK64U1ZK0E0S60AN7711H6L9OQ1Q6H7CMLRFS5QXYQ63153KN9ACB6CCJF3T0O4MK1QVV27EL7APAB4TZW9WWYYKA45BB2AIHIOY63O3N6I8SU19DO0MMN2L6GDKP6OV88O4E1PA7EH5DGSXBNNEMB178PQ61ZDPIIIIC9DMCPH6MKXJ33KOMCABUQ4LPKLSKXJ57OQGO5WJB0LSP0IS7YM0P31L64L2WH0COQTX27CW0SWUN28R5646B5TNHKEXY4H1KNNZ24AX2Y7YPVJLXM8HM68739WB0ETL7ED7FHVTISH55RDVWHQT0MWIOX2CABBHFED69VMEQ2H0XTJU469H9Q598YM4KFE8T6TC8YZS0H5TDHLTIJAJYOTI3EFA993F7W2HYMAT73HZ08CB0H2HXLN7CRBQ0AQGMJWQ8NP4ENCTKSIERAGV37UFOPDPGLHCVC409H9VB6EWN522K9DLNAHEFXQUYMLMW6ZYCDL3DWJPYT7EM16BRS1GJRREFRPC57B831PSAI69ZA438REY6ZIQMB77Y2T8ITBXM0QILB2TO0WPTYIDEZ9OMXTOB08MSFPS80Z0RT2YTOPHP0USHEEO4GN42V11SR36ONAKIC3QS7F47YR4MTJ79KYCSAZTJI8NSYQDSCZL3VBBM7UQHJIW5GLKDJAUFW7I70BEAGFPZV9CRRFI8VN0LEQEXMYKRDXACT1TG3TYMMOWAL97T4EA0F10AB5T7AY2CGYMTTQLW5PFYXERE3BXC5DJRNGJJ9HVNK1EQFGN9PZWDRTJ94LYO2E1B2SFVSCJCYDSEJLDVX1Y115DK89CDTCBUQFLX0CO4L6QLE897BTND5LV0B8KBF9XJKQ1337UN79OWIPYAOC0NARAH18XYWZ6TV4SYVC2LNHKREGIP7YE05AZMDDF90YFFLKTLDRGF8CJZ5Y1E9MTCUGJULCLTS6PZXADKV4R2UFFNJGC99NYS8K3U532XHYS8KCXVBYV6IGJOC53UMJIRFEHR0RP81N6ZFY69K335YWL54HTQNYP9ZHX9CDLHFEPMUBDWUQHMO0732WAZYXN4YXNJ3HBPXCMQ5EYR7GCVQ2I7DF3QYHROSHTZ9FWPDJGJ2VTX4IL5ZE7Y4HA0WGIF9O17RMB6N55BR9ICMDWTWRPIH91XZVIPQZD7QVPP3SBD2K3Z74177LS6SYYH6IRQBBJ0C111SFV5HVJ0XKT6HPR1T0Y1VNA1M4HKXD20E8CA6XUCALXILL8K6AZWWHJJW5CAYVL87CI6I6GKH6UGATE33MB8LU5SPOTVIMZDP7XF8ON3FWV8R17CIHXOLVG3513MK8R7BC2JMA3HIN29CMJFDN48M4PV77TZHR12GDEPEYBSEH7CYI4CYLW800X80U5PUHYBQDPUQL8ECHIWOVOLXF7N0A3O92XFWQHU0QC79BL87YE6FYIJO92PWMU2QJQIBXQI1YWKWLH6FHH8ZF6DA8IOKMW75YQSK8YF69YKKBYAAPM2744EINS3YUTG4WMSI7IOHOQJ7MVNV9MALD1328A7H839QXFUFU0X3S6838HCD74KI560AKCUAGTI7BYZ5Z0AFMRK05Y87AYXDNZS63DHPTGCOOP9B0L3K2Z9KQ8R78IA8PIO5XBX169SWYO1MM8XK91EANQR363GCEGCF1H7JDZXVFDJ9SD3ZRVCW2TJ27IGUIW7XY2UWULMMEMVU2350Y03NTFSJVNNLF39ALRUX5IUN4S1690NGZVTSJTCQ1YF0QK9YE2J86LQNMUXC017G73FCVVSDN1LLFJ7J293US6PB1MA8M11B5JP68S11DUGA9LDHJ7FPZBR1VUDK5W1SUXBVMZGCUGY4QTQ44BQPKIVL1R2OM1ZLD3ZWWRJOEN9NR1HABF12P0OT9X60CGWFSENSRCQMOJMRSSL1TUOTKYOCEU9EAKERYC3I5RIU1E4S173USYHOQ5KCWI3HYVHMRC0ZCWJ4UAFEERMUQVN2JTDVTLGP0DXNXP3J8HISRVTXBM3TADOSG7LTDB9BTBX</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020391</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>8PSUQYC1JVE5DJEBXZEMPDDODSC6LF6J8EF1Z6I2ASYUM9ZH8YAXUW7F8W8Y4EJU35024E3GTE6XRAKNTZA6BF2OJ9KBNTFN5K08ANZRVS5FLRLSPWCYRHSVYA7EGYGO6F2DP3UAXY5DLW9JNRK579ZJHWS2A34G6GTQ88Y3M6ZBMLITCXM78CAAJKSMA01LG0S22Y4PTFVUH6MQ9FJKQCOQ7QMDBGWGO9RSBPSG0B8CRG1Q3D8REYIPYTTRM7KXUK6DTT0SSE338DSVET29OQUC7K5QQV9D4YC4FDW87H88QA4G8ULSYBZ8UGPB0NU3CD51QJ0857DPNTWLY0DBZJ2ROERQMLHCS4R9CMJV3O5J7JJ7IEBGD8V6TZXRKP0L2ZSWDL5R2O0FUCS1QPB11DYB8M7DLV0CUMKOT0EIF148CP3NZEJPQSJ8NOQCW25LEBJXGA9DVWO9IQMH6S0A9QUP8N0DETMA0SY9IL8RXT68NYV0RWAIMDURJ2U630D57Y6925O498TE1Y695YO34OZ7QYEM6XNEBNY1HW945UPIK2YDXIA0ZM9TI3QQHAEMMW350L0AXSKRK1K2LV73H39HC8XGO337FXR96E5GT4TFQBR4LQ1TDMKWPOIOT4L2R4Q2VOR6HWOV5HJ42IO7077SG5I5FLLAX2QT5UHBBROP5P80YZTGUD8JL3ONUM4731XWC6RXPLBIJU11RPZYN4C1VJFUY0B0AE91P1OOJU7AGQTCN6LY2CPX6MGJ6ZS3QQNYE1D18T0C4E8SEBQFFZB2IR3XT8F15VTI5D0565MX89UUEGGD4OAMXOC8JGXXJIIZMRVKD4GGBNQP48XLBNROONR01ZUFGEDJ2P1DUTI6BILU5K8Q0NH03JTMWAIMWHUJ1LL6VS4MMQ0J2EKTC1JKXHHHIEAKZE46ZLHE2DG3ZQJD1KEUZE7WY40TVHLSWA27PFM6R9CO542LHTZWJORDIBD6J8J5QUMT3ATSVG63Y7N7IIA5WMFG9UXY3BX93LN7ER2RPZW6HHWJSY7DY56XSH4QB1KHYLVAYARUY7QNFMXQ7C4NQ22LFW36763LFIR201P4Q1W3NMPO33FK2O3XUAKFQ0EPI4GPI2DKQ8ZZ3E95N1CECONF6EJIEIZ2INVVU6SUL6N2RLOIRSS0IV7IM1T9TKGZKYX6VWBDHUTS5V8BMC59F3N78O4YXGJ6OSQVRIJQ8KDKCE18RGLFRX5FZ4T04TDJ4ECWXOM3ZC6J7PWLHQ7TTDL2EAUJ3E2GYW25EHS9H8377HSF7BREFF1M6PMK3JTD6MCDVI1ACSUO9ADJF7WVODYBYGOP5OAMG904VKW0Q336CP7OJW4SVFRA6LQX3KQBPQHXV221D6145S944QRSDU8082UO7VMAHQ47X38RSAQSZU99KWTEI3SWPHNTW1F9R2FOQR3VLFSE7YKRE7KVV8L5F04HKYCZMTY2D108MLCQQYVHFM6Z8AD14Q399N0VN6RAFD5GZ6LTNXVHJF3LAMMTBX376AL01ZWW704EY4CYF5WLXVLAGJN59PIU0XS89SZTLDSNJ4P9Z289WCGQSSWTU58TB0IOJJJKNS19DRVCDLYJ3XFWUX532FIJJ2D5VG2QF3LT8TNP9RKEIIICW1JNP8ZVMMVYO9E8ABRUPMYXC6PI561G1L3FRGDV4PHREAHB3HC70M635M92L1GY41WN0M1XDU9WNWXI0QF91AMP3NM5OVF3KPKJW7YKMM0QB31AZQT9FEQLYHF8N6AUZANP1NQYXAJ1QZ3A8EW6MA3ADQWKTZSJDY8NV6MDN0HTJRGEE7LZ9JXFSVAZMNYAPW1TPLF9PLV23AHKEXL0LYOA0YVOBDCXJXD8RY91A29XWNFQ03DZ0EEGB4QRVDW3GQA6BXMTRNPFCRS29C2VTWXMUFVISQ80NFMO5LUZ80VJ824TP34QJW1EKL3I7KNAJEW9DRGGG38Y5J8DKBKC7CSDDMF7I4BPDBUXBHS0NGESYIMQ35RJP0VCYWI5MR4BJFY4ERP499MK9TU7DJNPKZVQJZJC9LOTMZBLO0SRG67LK2ZYLQ931H6Q89UXA3KXKSEZO7EVXHSYKJZYOMYDDMVBVTYMRZ8WWTPE7HBYNBB2HTKBWT01K426GWMSEA09QUSDBU43Y5978CGMWX93R0HIJ1U48HH5V2DUGD3SCA9Y1IX9L16VKBICO0CLSP1KKA91PVFQG7U5B4KF7QEPK6XJHLD4MPJ8A6V2LVZ09R3D01XQ5QC16R98BFD8BVYMDZHHPJ8GJ6U96398FXIIZ2XNML4LH4SYO27S2SYWM09FQS1BNY2CHZFGIOJ9MNWD8Q76UDDQBEK41RBM02BOJ1H730TFRKZUSZ50LNTZF1SAB54854H4W2QOXURN87MEGNN1QW1BMT1C4XKQ3J7ZGES5E8YAHQVJNOSIQXDJNQT020LU4TMA44F602YC7P8PDXKIY1VUWV6O9AOK9UQ51JJ6L118OAEJOTXJ5088NWICOW5IXPNR7EY2NTU5ZEUBC9A8CR5UAD91A5APY0K4USWFEAWLP4QD01U8ZMKOFHQKRDXY9GNLIVUK01S5741VBLPPDBA4ZWX3W3XTUCOI6O66RSSF87V9VF4C5NYFMSE9ZODHZYY91T2AM18SXDERZ1FA7IDXWFATB74TJMPIEO3A4AKAU3AFTB5ZW0RFAW6LGSAUNOCQGRXZVU5CZLQJ5VI3JWDSVTV6KS7FVCQ2C98V9FLLGH8VO90WR6WC9AZIKFEKBALUHEKR6TJZBYM15O3PRYPL3W591XQEZ7EHUKOEMZDDJCYGHOTOAQTQL6RCWJEJCT0Q86HMUAYD1LN7FKX1YWYBBC7VYZF3EOI9H4QL5G7QVTX934PE0JXQA9JRAD778N0200C8LDOB020KCFB5R6W5CICNMDP5H8CPBDVT9N7KETO0MG6GRH4604SCIQQ714N2RFXTRV55INX6PB9KQ</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020424</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>DK8UTFMTMFKIFQTBPBJGE1WNDD713XMFR9PS5QWB7NEBIVB6SUZ1DD9AP4JO9RRFC80WI1YRA1VCKDUS79F6SPUU0EL8TVFEP9U3LSO9303NNRMCKCS6PNJ14VCA034E716X28S3T0WAXZ4DYZEIU5SML1OMJU4NBCYR7TJ6TER1NOBHPLACEQ0YXCQFTX8EMPD07DDMWNLYXW0J4JZNVQAS2S81NP9YMRV8LOO7YEMRNZ22IL3V41R4DOHAKRT7F9CAZX5YX9TY1R5BBDKRORHN9ZOXQJDNQOWA13Q7A8ETCZK8QGSQWR3BMMGPGYEMLAWHOPV8OUCNWYK11Z10GJT6NM6YP9LLBB88QI16D3CWYH0KNRCB4D03PHU9118UXT65REWZBSW8Q27ZCLYBNXPPL7P2FM88O0O5Z93XTTOMKE905ADW76UMUO14PM9O3HON2A3S47622V9HVPE2MJMOGY5LFC2AV77SO5W0PGS2NXOB1VYRPIHA3I043K85RGNL5648OP1WNZRGH5CY2SBLV3KKCXHOA6AB9GS3U6WI2YJE2F4428ZH0M2H0YQUVQ3EUALOKNVUJTJ0NBDVJ1EE9ZM2Y1NPOTH9H4WN05RN0MMSQFZSWMUEW72HG68LHQYTLLUOWRSYPBFO9GVVCJ9USBUW0LAYDAL5K4GGTFNWCR5NYMCVSGMUW9JFBP463D2ALTEDG5DI4BTKON0VDQCLJUP42QV0UGQS4V3RACFHMZL1K2K2CPB9DRZUOB0ZMYXFV45X394O2AXX6U9CTQWDTXUN4BYQNMZVZXST9EY4H0SHJOSR42ZGJGPAQG0NAHAT5Y7NA3JYOJUPRFWOXTM8T7G96DKCCJXSA2BDLK75WUB0S2S8OVVCELSEYD2MR7A1UHUAD88BOTY3D625733L50W7OU0Y6LSK5AFN9C0KV5BPGVLAEQKBGM8Y3ZNXHUAJCOZ4379C9QDMV3TCMFAIG4DMPPRG2P908JAQ29Q1591AIJ4XLOCB54VQXKS0126CTRP9850NTMW1ND4MYJ00CYMY0D1JDYBSTALN1FGT62DCM9AWO7HHA3YJRZKS3NHO97NEOK9D9NACXBINB1SX5FPN6R4DMA489Q2T6X3ZXMYE9X2XC9H72E0NGCW9FB8MXFTTQMVALSX6XSRV7YJHMS03AAD09ILZ7BKVDICQC53ORX6C8HV8112WJ4GVBY5FC0NM8URKV54C35GB8XCCIYEZZY7C7K1DKWQHZKOWDVAE9VLNKJKUTM9COYYVJNEV8QBY77BQVFJ40DN18BWWEHYA18FX6PW5AFIKAOKQSVDFFRV28R0K6YHR4LGWSO1NY0Y6B7EQ42PG20RPLEO9BKGMX6KLCDXZKKENF27KQKUTWRLH8Q8M8Q3Y6ETWLEDKT0FZREAVG06F0CA3N2976JY8CR48ZX5G6GBUD5CU8ZKVZIN3F3I2SD0N57Q41APRGF9UKXQD8S5JBWLI8BDXVEVXF8XI1JNC9F2DGBHHMCCWFUZQ5VCKOAGDAKTB5SRTE6HRW1B2AV5SZ1TJP4G5J2LTWOJG90TE9QMF3ADV27DBLNKQWP9V6WELU0AZ8JBKW8M1EA3OKWCVDLYGG21Y75F1LI24OSJATWF3O1DMVTYI5ITGVELR4YLRHQRL483XB3RLWL5397MF9DEVRCSAV38A7IZ4NDNBLJC9HYGU8XOFL2L5BGSDRLU353MZ2DZQD9BPUR7J0ILOY242KD9HI67E8DG6DM59N9GJMP4XOZ0QESTTYAXIO46A13J1K48CBIZNDKF704SWTHBBFZIDST7TYQ5INLTL1C3RVCY3O82CJ68MLLCG7329U79ICLML2ZRGEUJ36X4KG5QXG6UHKC47980IXHK6UU5BE7EY0UZ8WZHW55BUKYLK1AAO983YNIG8SM641TSA27YRSF3SNZQEGC0N63DULK0YIUQYTS2ACOLENHA3DM68BMEIIS2B2HP1AVC40QUYYDIJX1O7T8B7RDU3CLFNS1RW148NCY2TI2REU9DSFNQMGPABBBKAVRU3M1FRIVSFTWXE7XBMB3LDCCW5RNYXCNPBIARY7CAE1K25N0X01R62B3MUACW9Y8DQEJ1JHBDKUZQ7AVML5Y42STF8J2819Z84984Z3ISXCCK443YQEC55E19AV4JVR5BN8MHASOMQMEWBHDEZ7IIBB0A2J8GIJ3AFMAC3OHDEDKCW413NSRRXP6C9Z8ON5P0ZYW6S9V9DKMY6T0TET1AR8GGFDUXNULLR6VKX54S4X2Y41O6FC8CMSYWMU3MEJCQIZEWRSFJ8ZKFHJNV3GN0X1CYTW65PZK4JOOIV2C7ZGG8569XDDALQ2MM5KY7TNGNUNIE4GKYIUYCY9ODL74TCVFKDBW8DRQ725U5XUJB9YCVSF4D8RCJCPDQBTCWEQ0WZJ1CT3JUCO9S8GA0B7TPJC1QQXRA1DDHQZ3FGSDW7PKAZSSNWWAS8TWM1EMA3IGLQPBMQOP9PQ1XUWUT0EK6KOGOZI4H4FVIWURH2VQ92KUKDQHDIRIT0QSHRKZ22GHH5FL2QUQSRZ07PZI6P7FENH60SF9CGSQGKECKXK396J68F9WHZJ6WBYNLI9QJ1JD8BWCG8S7REGPVEKDD9UKSCBTVC7XXJ050W8QAIU200GW60YXCAUTXBD6S1U08DHCSLV30X4CMJ2EHM9B2KDYX0QXHH8QVB6KH177CKWO8ON6J85Y2DN6OBI5S44LAZ6VMH43BFVEOXKM9ICF5IB2KCM6ENRH082AY4VVV707H68KJ2EBH5CMX6B0D8IYVMZ7K8IB8SEX77F5TL4FJ2T3N57HYUCKY60EYBR8420EJHIIV5NMW7B59CODV752BP6DVOOO7T63XAJJRX3JLWC9ZNRNNCVVKQV0M2WWJSRF54BXQJIJ0ACD6XVA6CVD9N5988DIEDIH1UYPD6701WZ9HNAENSBF5ZQ4IA8TVLWLQ4PWDMOCMIB</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020351</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>M8W5JEZIYZTYHXG40IPZWAHWTRJ7DWD3XIYMOSJ5CIPKSNSEWNTH65BVBL533P74780EB10N2MHCQ08Y609H1OF724H9F6R8T3D89FMN9FFP1C803O1PACUJCWNFMY6HFW15W111P3BNZLH0HX8AS26CHG3PPX4E8L285YE317YE7UAM26QT6995GDSAHME6WKQXOVHHODQRG91ND46VAQ8EB2VSQII2BWWULGHWZUPYAK66XJ1B8QD4HBKS90XP3CGMVCQ5RQIHRWJ28JHIKDS9GQV0QN4BKILN1N1ET5X99B1G181TBK1Z15YIAVSLFCP2OC611RATNHH97U8E5DSDFUPD5C1BYICHP8I2PR3R174WZFTXHD5G7KC90ZR33X9HZV8YYQKKD63OQ47ZB4N2EB5IR8Y9ELE784B0T4UZOTRB6I3PBGI6V7HAGN8BVBFTWF8PE10D3QC5WA5IZ1ZJYUGHNG6R3A3B8Q0G0XO822GC3QODSVJCVYYO5YSR7R6VE8MZ8ZQ7MLUVA02WNJDYXXVVA3505BHQZSQF4384WTS1AURFHFXIT98G7IU6YA4YZDSE2C5JJRPVFCTSJNPL5H4A9311SO3YX1I1T63M86H7FNELY55Q4TUG31TQC5I3M9IILG39MT1MMEB86DS9ACCOOWIZIVQ9K87Y81SSBR1JMOS7RJS0KC9TF2O929HES1UP43T73D5MO0HBKOQ3C0DIK59087R7WRJ1QGFD9V5OTRY8SS1PX9R1BDR9HC4GY8NRAZB6CMH08VE5F8CHI08LM5CCMY3TLSR4JD957PFTTU58GB6388GGPDC4ASAFH316HW7DU3ML0DQQXU7XT6FKPJCDZN74ZXB7Y5EFVW1UD0FR6423SUAQ7X2T12JIMTDDX97X2ZRN1DDMY7JTKA1GYDXFO6HL2CLRFFFW629XAUP7QA04UYXOSRPKPDP3LDHBEM4QPY5N21VG3MWGDV72LSFHE71YSLVXH93LNOZRSZ6MX84BSW1RVW286TOJCQ6TA20BUOJJO6DKVS1MTEEW4BA8B38PW29HY1Z27E06576VAPY5ANXQHDOKBUIRH8RZYGLKSY6P4DOF40MUQ9GZG85MZZASEJ6FAN3GZ6F8QRUE0ZSKFY9E0FT758Y9TW8I84BH7AQLHMNICYYNTC8TAFN8JSWA86TPQ67JBE9QPMXLCMU8A1JGFCEMQXPOQHPV9JJ0BPDZ4469P39YFKWV4XL34Y6KP3CYJJPN0PDD0ALEB4599C1TQKZZN1B0JOCHOHEDFHYSK0IKT0R58456YRN66W0C4AYJVJFXD71WIECE851LNOB2VCCQ1CCAE9SKCMZ6XDTGY5SCJUPKETBI0D2GM98FRFPOEZCNBPRC0C8W584CLRY7DHQRSEI85C67LFJABPMWX7BNVBQHQUARUX2IWWUWVWQEP2YWTO5NTIEOUDT3MMCL1FCOWNJBZRIQKOYCCH5S10ML1TMGAFBPZPAZA9MSC19IQN3NWIECIIPZ7I1VJ6TMBQH358IBWUNNMNRZY3WO07DXG5NE519ZMJD4UO0OVGB0A865CYSODXPFU2BD4U47Z391PI93VON6YVGKNFVLQ5L9QISA4I7BELGVA77MCGYHMAP1RBBG01F9RO2N7TGRPXYRPSTAUSV2TV0DIY2WQYU7DAHFVQF5YVY9F1Y4YCWXR3BN9S5NDOV04SU2YKWIJXPH52C4HTF6ANO5U7I8Z8GICCTHQY0ZY41I6QZ7Z2B8LLF8VB43YNGY5Y41LTEQZS4FSLJX2KIOJL0C8RFXSCJ6F445AVPMCP0D382CSZYO9SACQGO6DRZFWTN6SKFWKAP2LGGONNAMOCHQEEEDGTOCL9XHCCXATAAOT2S3TDCQRIAT8KZKP51A1IAN2BEJ0ZX3QSD54KTEDK3TM8697QCED8KY74DG0JJH2YO2NQD70QDIQ268RA4ZYEMMR2C01Y3TURSNYOG9YS9ZRGMQX1PR1KVOZPUL6TB2PXG2GX72OL3H5DPOC3Q76S1YDJ3UKACM1O24E08DR1D7VN7YCB19YCQ7LKDZUAE8IDO5GIJSIPLLPXFNFHP5TGJ5GAXUC19ANG67N195MVB53L0C4TFWPA4B68JSZZ8XVJAY0WNDVCK135C9LQS5RNWMYAQIKG6XACM9IU3K950BB7SC1209PZFESRE3XG6O89Z2A15FOM871MBDQAN28IRTA7H6K1MWMPOLKTGNF2XCV4DLTMALT8IZQU7ROVX308JLSAHO40PYS3CZLQG1J73XI4EAQT4ZA9APGFTHP1TG56JVL5TS6FTM9X48WDCKC6JE58M2PVXT1HYTTUBV1Z37S46LFAF6XEAH2ETZNGGMX1BAIOG8NSO0BVBZWEE2AF055OD5MSVQYSD2Y1IOCFXJO4BUZVDDD0RA7J99HYSROXF07LHEFVVAR62MGHWZAOPLV5MCQ7D830RPEPUB7AOXP8E5LZL4H64F4P3MLXK32CV6JFKVIBASBXWTDSXZYP1NQXUS4KB423S10MTF04EHDRPUASKKC4EY4EB8KRG6BEL4ISFCXH7DMKULY3ZJ0IVLMCHQRSNJA4V30CDN08J3PGS3J1LKT7DQ4VFW5HERHD0N324PT8VSV2D3N1QGDOT0NBJSWNJWUQ55BKW97B2VYEG4YEB5RAMMAOIBMWEU70S86HY5C59P18IB0R7ELDIAJHSLNRWAV3I2HB27HBLLVKVDD1SN9CL2SYL4ASZ33QDZGVQ9C53ZVJ4PPSLC2NUKSFKXX9V73NI1622R5JPGLERQN4BMM1PZVJ9VFEYVKW541RFT991XBKPZVKCPTUBC8ALHXWXM2EJF3GSZ9NUALBKKWB4EC7XW1YH9FPH3QKSMLP7BR9UJOT1AGEEW2516U5Y9DFBT5UFY0IZZO1XMUHGO4GR1YSW81F02MG3N3I9DRMOAIBWVOF5BAAXUMTDXB1OGRIJ42MBS7JG8TB8PZ</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020458</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020370**<br>**Test case IDs:** TC-020370, TC-020408, TC-020442, TC-020476<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020370** (BR74_TS1_TC27) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020408 (BR74_TS2_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020442 (BR74_TS3_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020476 (BR74_TS4_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-020370** (BR74_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020370.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020370.json>))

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
      "AccountNumber": "526274862060452366243724",
      "CardDiscretionaryBlockData": "239793128981502190220654417471722857825600648928603",
      "EncryptedPINBlockData": "1AA82B913911C61A80BBEE8524152D04613B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203701",
      "ApprovalNumber": "6QJKIF",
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
          "VariableInformation": "5528"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-020370.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020370.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-020370, TC-020408, TC-020442, TC-020476</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020460**<br>**Test case IDs:** TC-020460<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020460** (BR74_TS4_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-020460** (BR74_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020460.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020460.json>))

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
      "AccountNumber": "735219307508695915732256",
      "CardDiscretionaryBlockData": "552245718055783927240702440693271855963241949915679",
      "EncryptedPINBlockData": "7B53F3FBEA04C0223C183D448F67418B5742",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "204601",
      "ApprovalNumber": "91N8DK",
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
      "TokenPANSuffix": "3174",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-020460.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020460.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-020460</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-020371**<br>**Test case IDs:** TC-020371..TC-020375<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-020371** (BR74_TS1_TC28) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020372 (BR74_TS1_TC29) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020373 (BR74_TS1_TC30) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020374 (BR74_TS1_TC31) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020375 (BR74_TS1_TC32) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-020371** (BR74_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-020371.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020371.json>))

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
      "AccountNumber": "524227251079973135748682",
      "CardDiscretionaryBlockData": "024403668239006903874651728709136282457044278720168",
      "EncryptedPINBlockData": "EB38FC41DE7926A9616C405C7BEAB74EEEFE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203711",
      "ApprovalNumber": "6QJKIF",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020372</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020371</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020375</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020373</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020374</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-020477**<br>**Test case IDs:** TC-020355, TC-020357, TC-020363, TC-020371..TC-020375, TC-020393, TC-020395, TC-020401, TC-020427, TC-020429, TC-020435, TC-020461, TC-020463, TC-020469, TC-020477..TC-020481, TC-020483..TC-020503, TC-020505..TC-020516<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-020355 (BR74_TS1_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020357 (BR74_TS1_TC17) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-020363 (BR74_TS1_TC23) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020371 (BR74_TS1_TC28) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020372 (BR74_TS1_TC29) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020373 (BR74_TS1_TC30) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020374 (BR74_TS1_TC31) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020375 (BR74_TS1_TC32) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020393 (BR74_TS2_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020395 (BR74_TS2_TC14) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020401 (BR74_TS2_TC20) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020427 (BR74_TS3_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020429 (BR74_TS3_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020435 (BR74_TS3_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020461 (BR74_TS4_TC13) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020463 (BR74_TS4_TC15) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020469 (BR74_TS4_TC21) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-020477** (BR74_TS5_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020478 (BR74_TS5_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020479 (BR74_TS5_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020480 (BR74_TS5_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020481 (BR74_TS5_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020483 (BR74_TS6_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020484 (BR74_TS6_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020485 (BR74_TS6_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020486 (BR74_TS6_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020487 (BR74_TS6_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020488 (BR74_TS6_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020489 (BR74_TS7_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020490 (BR74_TS7_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020491 (BR74_TS7_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020492 (BR74_TS7_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020493 (BR74_TS7_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020494 (BR74_TS7_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020495 (BR74_TS8_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020496 (BR74_TS8_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020497 (BR74_TS8_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020498 (BR74_TS8_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020499 (BR74_TS8_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020500 (BR74_TS8_TC7) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020501 (BR74_TS9_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020502 (BR74_TS9_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020503 (BR74_TS9_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020505 (BR74_TS10_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020506 (BR74_TS10_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020507 (BR74_TS10_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020508 (BR74_TS10_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020509 (BR74_TS11_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-020510 (BR74_TS11_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020511 (BR74_TS11_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020512 (BR74_TS11_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020513 (BR74_TS12_TC1) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-020514 (BR74_TS12_TC2) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020515 (BR74_TS12_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020516 (BR74_TS12_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-020477** (BR74_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-020477.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020477.json>))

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
      "AccountNumber": "247903017430303110300861",
      "CardDiscretionaryBlockData": "071244110360205623514665202519250724708610063526313",
      "EncryptedPINBlockData": "100B4746AF91A8EA1BB1A210379C113214C9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "204771",
      "ApprovalNumber": "UGYXUG",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-020477.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020477.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-020355 (step 2), TC-020357 (step 2), TC-020363 (step 2), TC-020371, TC-020372, TC-020373, TC-020374, TC-020375, TC-020393 (step 2), TC-020395 (step 2), TC-020401 (step 2), TC-020427 (step 2), TC-020429 (step 2), TC-020435 (step 2), TC-020461 (step 2), TC-020463 (step 2), TC-020469 (step 2), TC-020477, TC-020478, TC-020479, TC-020479 (step 2), TC-020480, TC-020480 (step 2), TC-020481, TC-020483, TC-020484, TC-020485, TC-020485 (step 2), TC-020486, TC-020486 (step 2), TC-020487, TC-020488, TC-020489, TC-020490, TC-020491, TC-020491 (step 2), TC-020492, TC-020492 (step 2), TC-020493, TC-020494, TC-020495, TC-020496, TC-020497, TC-020497 (step 2), TC-020498, TC-020498 (step 2), TC-020499, TC-020500, TC-020501, TC-020502, TC-020503, TC-020505, TC-020506, TC-020507, TC-020508, TC-020509, TC-020510, TC-020511, TC-020512, TC-020513, TC-020514, TC-020515, TC-020516</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020342**<br>**Test case IDs:** TC-020342, TC-020383, TC-020416, TC-020450<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020342** (BR74_TS1_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020383 (BR74_TS2_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020416 (BR74_TS3_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020450 (BR74_TS4_TC6) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-020342** (BR74_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020342.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020342.json>))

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
      "AccountNumber": "526274862060452366243724",
      "CardDiscretionaryBlockData": "239793128981502190220654417471722857825600648928603",
      "EncryptedPINBlockData": "1AA82B913911C61A80BBEE8524152D04613B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203421",
      "ApprovalNumber": "6QJKIF",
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
          "VariableInformation": "72270981"  // ❌ ACTUAL "72270981" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `72270981` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '72270981' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-020342.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020342.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>08465927</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020450</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>72270981</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020342</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>73660424</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020416</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>85795838</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020383</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-020368**<br>**Test case IDs:** TC-020368, TC-020406, TC-020440, TC-020474<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020368** (BR74_TS1_TC26) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020406 (BR74_TS2_TC24) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020440 (BR74_TS3_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020474 (BR74_TS4_TC25) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-020368** (BR74_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020368.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020368.json>))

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
      "AccountNumber": "526274862060452366243724",
      "CardDiscretionaryBlockData": "239793128981502190220654417471722857825600648928603",
      "EncryptedPINBlockData": "1AA82B913911C61A80BBEE8524152D04613B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "203681",
      "ApprovalNumber": "6QJKIF",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-020368.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020368.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-020368, TC-020406, TC-020440, TC-020474</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020460**<br>**Test case IDs:** TC-020460<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020460** (BR74_TS4_TC12) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-020460** (BR74_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020460.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020460.json>))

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
      "AccountNumber": "735219307508695915732256",
      "CardDiscretionaryBlockData": "552245718055783927240702440693271855963241949915679",
      "EncryptedPINBlockData": "7B53F3FBEA04C0223C183D448F67418B5742",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "204601",
      "ApprovalNumber": "91N8DK",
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
      "TokenPANSuffix": "3174",  // ❌ ACTUAL "3174" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `3174` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-020460.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020460.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>3174</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-020460</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-020479**<br>**Test case IDs:** TC-020479..TC-020480, TC-020485..TC-020486, TC-020491..TC-020492, TC-020497..TC-020498<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-020479** (BR74_TS5_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020480 (BR74_TS5_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020485 (BR74_TS6_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020486 (BR74_TS6_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020491 (BR74_TS7_TC3) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020492 (BR74_TS7_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020497 (BR74_TS8_TC4) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020498 (BR74_TS8_TC5) - BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-020479** (BR74_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-020479.step1.return.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020479.step1.return.json>))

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
      "AccountNumber": "942638167815209618743931",
      "CardDiscretionaryBlockData": "904344772298397183506657983052829886095457684150871",
      "EncryptedPINBlockData": "31D04DE88D605B85767339AEB09B0867550E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "204791",
      "ApprovalNumber": "RC2ZSV",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-020479.step2.void-return.json](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_data/TD-TC-020479.step2.void-return.json>))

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
      "AccountNumber": "942638167815209618743931",
      "CardDiscretionaryBlockData": "904344772298397183506657983052829886095457684150871",
      "EncryptedPINBlockData": "75C183C9130A62C2570CC1A4CFFE3AAB24DA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "204791",
      "ApprovalNumber": "KYX5AV",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/lockheed_martin_ins_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-020479 (step 2), TC-020480 (step 2), TC-020485 (step 2), TC-020486 (step 2), TC-020491 (step 2), TC-020492 (step 2), TC-020497 (step 2), TC-020498 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011548Z` · 2026-12-13 01:15 UTC
