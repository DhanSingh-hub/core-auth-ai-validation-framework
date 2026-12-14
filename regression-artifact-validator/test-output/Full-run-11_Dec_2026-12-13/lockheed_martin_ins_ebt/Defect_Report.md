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

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233046Z` · 2026-12-12 23:34 UTC
