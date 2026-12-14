# Full-run-11_Dec - acs_direct_ebt (BR83 BUYPASS ATL105 ACS Direct EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/acs_direct_ebt](<../../../Full-run-11_Dec/acs_direct_ebt>) - BR `acs_direct_ebt` (BR83 BUYPASS ATL105 ACS Direct EBT, build `full-atl105-29f69d1daa`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-022446**<br>**Test case IDs:** TC-022446..TC-022447, TC-022449..TC-022451, TC-022453..TC-022454, TC-022458..TC-022462, TC-022464..TC-022476, TC-022479, TC-022481..TC-022488, TC-022490..TC-022492, TC-022494..TC-022495, TC-022499..TC-022502, TC-022504..TC-022514, TC-022516..TC-022517, TC-022519..TC-022521, TC-022523..TC-022525, TC-022527..TC-022528, TC-022532..TC-022535, TC-022537..TC-022548, TC-022550..TC-022551, TC-022553..TC-022555, TC-022557..TC-022559, TC-022561..TC-022562, TC-022566..TC-022569, TC-022571..TC-022582, TC-022584..TC-022585, TC-022587..TC-022592, TC-022594..TC-022614, TC-022616..TC-022627<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-022446** (BR83_TS1_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-022447 (BR83_TS1_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-022449 (BR83_TS1_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-022450 (BR83_TS1_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-022451 (BR83_TS1_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-022453 (BR83_TS1_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022454 (BR83_TS1_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-022458 (BR83_TS1_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-022459 (BR83_TS1_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-022460 (BR83_TS1_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-022461 (BR83_TS1_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-022462 (BR83_TS1_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-022464 (BR83_TS1_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-022465 (BR83_TS1_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-022466 (BR83_TS1_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022467 (BR83_TS1_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-022468 (BR83_TS1_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022469 (BR83_TS1_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022470 (BR83_TS1_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022471 (BR83_TS1_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-022472 (BR83_TS1_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-022473 (BR83_TS1_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-022474 (BR83_TS1_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022475 (BR83_TS1_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022476 (BR83_TS1_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022479 (BR83_TS1_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022481 (BR83_TS1_TC27) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022482 (BR83_TS1_TC28) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022483 (BR83_TS1_TC29) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022484 (BR83_TS1_TC30) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022485 (BR83_TS1_TC31) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022486 (BR83_TS1_TC32) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-022487 (BR83_TS2_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022488 (BR83_TS2_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022490 (BR83_TS2_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022491 (BR83_TS2_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022492 (BR83_TS2_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022494 (BR83_TS2_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022495 (BR83_TS2_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022499 (BR83_TS2_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022500 (BR83_TS2_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022501 (BR83_TS2_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022502 (BR83_TS2_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022504 (BR83_TS2_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022505 (BR83_TS2_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022506 (BR83_TS2_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022507 (BR83_TS2_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022508 (BR83_TS2_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022509 (BR83_TS2_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022510 (BR83_TS2_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022511 (BR83_TS2_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022512 (BR83_TS2_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022513 (BR83_TS2_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022514 (BR83_TS2_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022516 (BR83_TS2_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022517 (BR83_TS2_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022519 (BR83_TS2_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022520 (BR83_TS3_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022521 (BR83_TS3_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022523 (BR83_TS3_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022524 (BR83_TS3_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022525 (BR83_TS3_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022527 (BR83_TS3_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022528 (BR83_TS3_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022532 (BR83_TS3_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022533 (BR83_TS3_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022534 (BR83_TS3_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022535 (BR83_TS3_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022537 (BR83_TS3_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-022538 (BR83_TS3_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022539 (BR83_TS3_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022540 (BR83_TS3_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022541 (BR83_TS3_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022542 (BR83_TS3_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022543 (BR83_TS3_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022544 (BR83_TS3_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022545 (BR83_TS3_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022546 (BR83_TS3_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022547 (BR83_TS3_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022548 (BR83_TS3_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022550 (BR83_TS3_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022551 (BR83_TS3_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022553 (BR83_TS3_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022554 (BR83_TS4_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022555 (BR83_TS4_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022557 (BR83_TS4_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022558 (BR83_TS4_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022559 (BR83_TS4_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022561 (BR83_TS4_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022562 (BR83_TS4_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022566 (BR83_TS4_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022567 (BR83_TS4_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022568 (BR83_TS4_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022569 (BR83_TS4_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022571 (BR83_TS4_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-022572 (BR83_TS4_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022573 (BR83_TS4_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022574 (BR83_TS4_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022575 (BR83_TS4_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022576 (BR83_TS4_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022577 (BR83_TS4_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022578 (BR83_TS4_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022579 (BR83_TS4_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022580 (BR83_TS4_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022581 (BR83_TS4_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022582 (BR83_TS4_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022584 (BR83_TS4_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022585 (BR83_TS4_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022587 (BR83_TS4_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022588 (BR83_TS5_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022589 (BR83_TS5_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-022590 (BR83_TS5_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022591 (BR83_TS5_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022592 (BR83_TS5_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022594 (BR83_TS6_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022595 (BR83_TS6_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022596 (BR83_TS6_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022597 (BR83_TS6_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022598 (BR83_TS6_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022599 (BR83_TS6_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022600 (BR83_TS7_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022601 (BR83_TS7_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022602 (BR83_TS7_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022603 (BR83_TS7_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022604 (BR83_TS7_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022605 (BR83_TS7_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022606 (BR83_TS8_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022607 (BR83_TS8_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022608 (BR83_TS8_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022609 (BR83_TS8_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022610 (BR83_TS8_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022611 (BR83_TS8_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022612 (BR83_TS9_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-022613 (BR83_TS9_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-022614 (BR83_TS9_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022616 (BR83_TS10_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-022617 (BR83_TS10_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-022618 (BR83_TS10_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022619 (BR83_TS10_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022620 (BR83_TS11_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-022621 (BR83_TS11_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-022622 (BR83_TS11_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022623 (BR83_TS11_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022624 (BR83_TS12_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-022625 (BR83_TS12_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-022626 (BR83_TS12_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022627 (BR83_TS12_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-022446** (BR83_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022446.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022446.json>))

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
      "AccountNumber": "582911506766014588392009",
      "CardDiscretionaryBlockData": "163221878732512074967441725117395486647447517661398",
      "EncryptedPINBlockData": "B38955AFDAC016D59622493CF49FC11AF4B1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224461",
      "ApprovalNumber": "ZE3C49",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-022446.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022446.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-022542 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-022620, TC-022621, TC-022622, TC-022623</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-022540 (step 2), TC-022541 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-022520, TC-022521, TC-022523, TC-022524, TC-022525, TC-022527, TC-022528, TC-022532, TC-022533, TC-022534, TC-022535, TC-022537, TC-022538, TC-022538 (step 2), TC-022539, TC-022539 (step 2), TC-022540, TC-022541, TC-022542, TC-022543, TC-022543 (step 2), TC-022543 (step 3), TC-022544, TC-022544 (step 2), TC-022545, TC-022545 (step 2), TC-022545 (step 3), TC-022545 (step 4), TC-022546, TC-022546 (step 2), TC-022547, TC-022547 (step 2), TC-022548, TC-022550, TC-022551, TC-022553, TC-022600, TC-022601, TC-022602, TC-022602 (step 2), TC-022603, TC-022603 (step 2), TC-022604, TC-022605</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-022470 (step 2), TC-022508 (step 2), TC-022576 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-022612, TC-022613, TC-022614, TC-022616, TC-022617, TC-022618, TC-022619, TC-022624, TC-022625, TC-022626, TC-022627</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-022468 (step 2), TC-022469 (step 2), TC-022506 (step 2), TC-022507 (step 2), TC-022574 (step 2), TC-022575 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-022446, TC-022447, TC-022449, TC-022450, TC-022451, TC-022453, TC-022454, TC-022458, TC-022459, TC-022460, TC-022461, TC-022462, TC-022464, TC-022465, TC-022466, TC-022466 (step 2), TC-022467, TC-022467 (step 2), TC-022468, TC-022469, TC-022470, TC-022471, TC-022471 (step 2), TC-022471 (step 3), TC-022472, TC-022472 (step 2), TC-022473, TC-022473 (step 2), TC-022473 (step 3), TC-022473 (step 4), TC-022474, TC-022474 (step 2), TC-022475, TC-022475 (step 2), TC-022476, TC-022479, TC-022481, TC-022482, TC-022483, TC-022484, TC-022485, TC-022486, TC-022487, TC-022488, TC-022490, TC-022491, TC-022492, TC-022494, TC-022495, TC-022499, TC-022500, TC-022501, TC-022502, TC-022504, TC-022504 (step 2), TC-022505, TC-022505 (step 2), TC-022506, TC-022507, TC-022508, TC-022509, TC-022509 (step 2), TC-022509 (step 3), TC-022510, TC-022510 (step 2), TC-022511, TC-022511 (step 2), TC-022511 (step 3), TC-022511 (step 4), TC-022512, TC-022512 (step 2), TC-022513, TC-022513 (step 2), TC-022514, TC-022516, TC-022517, TC-022519, TC-022554, TC-022555, TC-022557, TC-022558, TC-022559, TC-022561, TC-022562, TC-022566, TC-022567, TC-022568, TC-022569, TC-022571, TC-022572, TC-022572 (step 2), TC-022573, TC-022573 (step 2), TC-022574, TC-022575, TC-022576, TC-022577, TC-022577 (step 2), TC-022577 (step 3), TC-022578, TC-022578 (step 2), TC-022579, TC-022579 (step 2), TC-022579 (step 3), TC-022579 (step 4), TC-022580, TC-022580 (step 2), TC-022581, TC-022581 (step 2), TC-022582, TC-022584, TC-022585, TC-022587, TC-022588, TC-022589, TC-022590, TC-022590 (step 2), TC-022591, TC-022591 (step 2), TC-022592, TC-022594, TC-022595, TC-022596, TC-022596 (step 2), TC-022597, TC-022597 (step 2), TC-022598, TC-022599, TC-022606, TC-022607, TC-022608, TC-022608 (step 2), TC-022609, TC-022609 (step 2), TC-022610, TC-022611</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-022446**<br>**Test case IDs:** TC-022446..TC-022447, TC-022449..TC-022451, TC-022453..TC-022454, TC-022458..TC-022462, TC-022464..TC-022476, TC-022479, TC-022481..TC-022482, TC-022487..TC-022488, TC-022490..TC-022492, TC-022494..TC-022495, TC-022499..TC-022502, TC-022504..TC-022514, TC-022516..TC-022517, TC-022519..TC-022521, TC-022523..TC-022525, TC-022527..TC-022528, TC-022532..TC-022535, TC-022537..TC-022548, TC-022550..TC-022551, TC-022553..TC-022555, TC-022557..TC-022559, TC-022561..TC-022562, TC-022566..TC-022569, TC-022571..TC-022582, TC-022584..TC-022585, TC-022587<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-022446** (BR83_TS1_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-022447 (BR83_TS1_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-022449 (BR83_TS1_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-022450 (BR83_TS1_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-022451 (BR83_TS1_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-022453 (BR83_TS1_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022454 (BR83_TS1_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-022458 (BR83_TS1_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-022459 (BR83_TS1_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-022460 (BR83_TS1_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-022461 (BR83_TS1_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-022462 (BR83_TS1_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-022464 (BR83_TS1_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-022465 (BR83_TS1_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-022466 (BR83_TS1_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022467 (BR83_TS1_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-022468 (BR83_TS1_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022469 (BR83_TS1_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022470 (BR83_TS1_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022471 (BR83_TS1_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-022472 (BR83_TS1_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-022473 (BR83_TS1_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-022474 (BR83_TS1_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022475 (BR83_TS1_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022476 (BR83_TS1_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022479 (BR83_TS1_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022481 (BR83_TS1_TC27) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022482 (BR83_TS1_TC28) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022487 (BR83_TS2_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022488 (BR83_TS2_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022490 (BR83_TS2_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022491 (BR83_TS2_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022492 (BR83_TS2_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022494 (BR83_TS2_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022495 (BR83_TS2_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022499 (BR83_TS2_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022500 (BR83_TS2_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022501 (BR83_TS2_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022502 (BR83_TS2_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022504 (BR83_TS2_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022505 (BR83_TS2_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022506 (BR83_TS2_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022507 (BR83_TS2_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022508 (BR83_TS2_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022509 (BR83_TS2_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022510 (BR83_TS2_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022511 (BR83_TS2_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022512 (BR83_TS2_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022513 (BR83_TS2_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022514 (BR83_TS2_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022516 (BR83_TS2_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022517 (BR83_TS2_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022519 (BR83_TS2_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022520 (BR83_TS3_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022521 (BR83_TS3_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022523 (BR83_TS3_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022524 (BR83_TS3_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022525 (BR83_TS3_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022527 (BR83_TS3_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022528 (BR83_TS3_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022532 (BR83_TS3_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022533 (BR83_TS3_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022534 (BR83_TS3_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022535 (BR83_TS3_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022537 (BR83_TS3_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-022538 (BR83_TS3_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022539 (BR83_TS3_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022540 (BR83_TS3_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022541 (BR83_TS3_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022542 (BR83_TS3_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022543 (BR83_TS3_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022544 (BR83_TS3_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022545 (BR83_TS3_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022546 (BR83_TS3_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022547 (BR83_TS3_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022548 (BR83_TS3_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022550 (BR83_TS3_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022551 (BR83_TS3_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022553 (BR83_TS3_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022554 (BR83_TS4_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022555 (BR83_TS4_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022557 (BR83_TS4_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022558 (BR83_TS4_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022559 (BR83_TS4_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022561 (BR83_TS4_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022562 (BR83_TS4_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022566 (BR83_TS4_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022567 (BR83_TS4_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022568 (BR83_TS4_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022569 (BR83_TS4_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022571 (BR83_TS4_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-022572 (BR83_TS4_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022573 (BR83_TS4_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022574 (BR83_TS4_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022575 (BR83_TS4_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022576 (BR83_TS4_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022577 (BR83_TS4_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022578 (BR83_TS4_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022579 (BR83_TS4_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022580 (BR83_TS4_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022581 (BR83_TS4_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022582 (BR83_TS4_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022584 (BR83_TS4_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022585 (BR83_TS4_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022587 (BR83_TS4_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-022446** (BR83_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022446.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022446.json>))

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
      "AccountNumber": "582911506766014588392009",
      "CardDiscretionaryBlockData": "163221878732512074967441725117395486647447517661398",
      "EncryptedPINBlockData": "B38955AFDAC016D59622493CF49FC11AF4B1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224461",
      "ApprovalNumber": "ZE3C49",  // ❌ ACTUAL "ZE3C49" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `ZE3C49` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-022446.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022446.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>01CB4B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022473</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>06UH2K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022577 (step 3)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0D1J3T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022509</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1JYH1X</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-022520, TC-022521, TC-022523, TC-022524, TC-022525, TC-022527, TC-022528, TC-022532, TC-022533, TC-022534, TC-022535, TC-022537, TC-022550, TC-022551, TC-022553</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>22LQB7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022547</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>32C67F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022578</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4DMMDP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022512</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4ECGJ2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022475</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4VAYX5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022573</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>51U9AN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022541</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>55SEU9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022540</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5R1J8G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022542</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>70SU3V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022470</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>83NGBX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022506</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8SLPZW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022472</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>932FMQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022507</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9WP94W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022471 (step 3)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9Z7SKV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022548</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A6NA78</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022504</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ATLIV9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022572</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BB7KN6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022543 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BEUGWV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022582</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C7ET0R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022471</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CPYZ1Z</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-022487, TC-022488, TC-022490, TC-022491, TC-022492, TC-022494, TC-022495, TC-022499, TC-022500, TC-022501, TC-022502, TC-022516, TC-022517, TC-022519</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CTUDHF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022575</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DKWJVX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022545</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DZTE48</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022476</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G210FB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022579</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G5GL6G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022510</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GIWW96</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022546</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HYO0ZV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022513</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I240RY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022581</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I885RX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022538</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IVYUKC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022576</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JE1K6A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022466</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KP7XEJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022468</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KQZYLU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022514</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L5JA2H</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-022554, TC-022555, TC-022557, TC-022558, TC-022559, TC-022561, TC-022562, TC-022566, TC-022567, TC-022568, TC-022569, TC-022571, TC-022584, TC-022585, TC-022587</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LN222B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022505</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MAMTLU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022509 (step 3)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OM1CGD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022467</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RNXLBE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022539</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TAAUT4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022577</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UCPBOB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022580</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UJ9EKF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022543</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UQFD6D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022544</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V2V4K2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022511</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VQ0LE4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022508</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WTAM6U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022474</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YCY343</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022469</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Z3KP8Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022574</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZE3C49</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-022446, TC-022447, TC-022449, TC-022450, TC-022451, TC-022453, TC-022454, TC-022458, TC-022459, TC-022460, TC-022461, TC-022462, TC-022464, TC-022465, TC-022479, TC-022481, TC-022482</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-022446**<br>**Test case IDs:** TC-022446..TC-022447, TC-022449..TC-022451, TC-022453..TC-022454, TC-022458..TC-022462, TC-022464..TC-022476, TC-022479, TC-022481..TC-022488, TC-022490..TC-022492, TC-022494..TC-022495, TC-022499..TC-022502, TC-022504..TC-022514, TC-022516..TC-022517, TC-022519, TC-022588..TC-022592, TC-022594..TC-022599, TC-022612..TC-022614, TC-022616..TC-022619<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-022446** (BR83_TS1_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-022447 (BR83_TS1_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-022449 (BR83_TS1_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-022450 (BR83_TS1_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-022451 (BR83_TS1_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-022453 (BR83_TS1_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022454 (BR83_TS1_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-022458 (BR83_TS1_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-022459 (BR83_TS1_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-022460 (BR83_TS1_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-022461 (BR83_TS1_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-022462 (BR83_TS1_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-022464 (BR83_TS1_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-022465 (BR83_TS1_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-022466 (BR83_TS1_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022467 (BR83_TS1_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-022468 (BR83_TS1_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022469 (BR83_TS1_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022470 (BR83_TS1_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022471 (BR83_TS1_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-022472 (BR83_TS1_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-022473 (BR83_TS1_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-022474 (BR83_TS1_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022475 (BR83_TS1_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022476 (BR83_TS1_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022479 (BR83_TS1_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022481 (BR83_TS1_TC27) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022482 (BR83_TS1_TC28) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022483 (BR83_TS1_TC29) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022484 (BR83_TS1_TC30) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022485 (BR83_TS1_TC31) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022486 (BR83_TS1_TC32) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-022487 (BR83_TS2_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022488 (BR83_TS2_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022490 (BR83_TS2_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022491 (BR83_TS2_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022492 (BR83_TS2_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022494 (BR83_TS2_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022495 (BR83_TS2_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022499 (BR83_TS2_TC8) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022500 (BR83_TS2_TC9) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022501 (BR83_TS2_TC10) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022502 (BR83_TS2_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022504 (BR83_TS2_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022505 (BR83_TS2_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022506 (BR83_TS2_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022507 (BR83_TS2_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022508 (BR83_TS2_TC16) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022509 (BR83_TS2_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022510 (BR83_TS2_TC18) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022511 (BR83_TS2_TC19) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022512 (BR83_TS2_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022513 (BR83_TS2_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022514 (BR83_TS2_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022516 (BR83_TS2_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022517 (BR83_TS2_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022519 (BR83_TS2_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022588 (BR83_TS5_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022589 (BR83_TS5_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-022590 (BR83_TS5_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022591 (BR83_TS5_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022592 (BR83_TS5_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022594 (BR83_TS6_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022595 (BR83_TS6_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022596 (BR83_TS6_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022597 (BR83_TS6_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022598 (BR83_TS6_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022599 (BR83_TS6_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022612 (BR83_TS9_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-022613 (BR83_TS9_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-022614 (BR83_TS9_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022616 (BR83_TS10_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-022617 (BR83_TS10_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-022618 (BR83_TS10_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022619 (BR83_TS10_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-022446** (BR83_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022446.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022446.json>))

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
      "AccountNumber": "582911506766014588392009",
      "CardDiscretionaryBlockData": "163221878732512074967441725117395486647447517661398",  // ❌ ACTUAL "163221878732512074967441725117395486647447517661398" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "B38955AFDAC016D59622493CF49FC11AF4B1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224461",
      "ApprovalNumber": "ZE3C49",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `163221878732512074967441725117395486647447517661398` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-022446.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022446.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>000035803308463877597053948841570867589693001084563</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022513, TC-022513 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>012403645008235363148613979456413059044699879933270</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022485</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>024306813108513946495376703044984539625212387045334</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-022511, TC-022511 (step 2), TC-022511 (step 3), TC-022511 (step 4)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>077445457097982622346237016050406987500812539612921</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022488</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>142236022530448616127647169871443958005706350612679</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022486</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>162353257543402483176499858817930221620196380908982</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022512, TC-022512 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>163221878732512074967441725117395486647447517661398</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-022446, TC-022449, TC-022450, TC-022451, TC-022453, TC-022454, TC-022458, TC-022459, TC-022460, TC-022461, TC-022464, TC-022465, TC-022479, TC-022481</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>186190931202620260505468423062198138842266737813706</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022617</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>190075132194711050713311032033438096251467175344191</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022595</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>202293566741997163989824229178321330250168634030427</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022510, TC-022510 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>209661563964562190634118422954563004137732394631144</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022470 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>229458012125147282212285345357885730197140571925889</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022462</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>233399948804624387342314776908397465672780852742424</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022618</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>309900109725427735291212530746237042674866654674908</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022589</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>315282608655391225122151455457826242133815433786974</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022476</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>328160299792470180579407696292691441837662299120617</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022616, TC-022619</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>360989662013416196295007225268408893465377561178819</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022594, TC-022599</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>378653322962188110185524343574220728452731910214047</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022590, TC-022590 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>381864369173910444234855578020087166734904432321847</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022468, TC-022468 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>382314149869846157410012607957174418955191536026868</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022505, TC-022505 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>390117991951273079643666144730343851521717842556164</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022502</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>434406494448008538975542532937621659588994388028039</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-022487, TC-022490, TC-022491, TC-022492, TC-022494, TC-022495, TC-022499, TC-022500, TC-022501, TC-022516, TC-022517, TC-022519</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>440428196092676726271989082296806046966216116534341</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022508</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>451943036828764950585148858403777995765653886992649</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022596, TC-022596 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>477114345510900131827430228040610184703276868781859</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022506, TC-022506 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>483382021130211322487407245379312908990577459230918</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022507, TC-022507 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>493303255681286227583198407263755157135154989668679</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022472, TC-022472 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>565688063836808483144262985210378195893275389105242</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022514</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>567449281813699343570985346064435704314925134419593</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022508 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>574634886665496165375321407351697694388235438419406</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022597, TC-022597 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>589892554039150102643809410740441217631475468855249</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022482</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>598849089050928707371887316750205160719110611719285</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022504, TC-022504 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>601075653734466600705967374932003342683325348162059</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022475, TC-022475 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>685479062694920033466426468091193717894235424155797</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022469, TC-022469 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>691888314766498739826848081833913052096093974553097</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022466, TC-022466 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>706490064913754161988707108508292990392703833306099</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022467, TC-022467 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>794591073634266345675717890270123522643558225690565</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022509, TC-022509 (step 2), TC-022509 (step 3)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>797041467013806613895449779406016133505286320720232</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022484</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>801891066155875728910160921610068776039158822805895</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022598</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>806532450839318878807309526683903195236030006141221</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022592</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>841541827813645470884882755964070880702585124596136</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022483</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>868483904321687732323575444347710772829565664323827</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022613</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>880905109103572302266631736214359092056978056736875</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-022473, TC-022473 (step 2), TC-022473 (step 3), TC-022473 (step 4)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>890370310548663531652455969130307055704279017072583</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022612</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>894349036408896274451893256359169377353297018706907</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022588</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>904937211323505214096464853091554983099771246125617</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022614</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>908575303482003510808647357312590801963689367532917</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022591, TC-022591 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>938448564976827710458531655206515274166677802144084</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022470</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>958151188617366782407014577178093999254527675166442</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022447</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>979632788632554082946446949717968367344065673367223</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022471, TC-022471 (step 2), TC-022471 (step 3)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>995180196608815428069219807833548846026621311350673</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022474, TC-022474 (step 2)</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-022474**<br>**Test case IDs:** TC-022474..TC-022476, TC-022512..TC-022514, TC-022546..TC-022548, TC-022580..TC-022582, TC-022591..TC-022592, TC-022597..TC-022598, TC-022603..TC-022604, TC-022609..TC-022610, TC-022614, TC-022618, TC-022622, TC-022626<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-022474** (BR83_TS1_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022475 (BR83_TS1_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022476 (BR83_TS1_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022512 (BR83_TS2_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022513 (BR83_TS2_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022514 (BR83_TS2_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022546 (BR83_TS3_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022547 (BR83_TS3_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022548 (BR83_TS3_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022580 (BR83_TS4_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022581 (BR83_TS4_TC22) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022582 (BR83_TS4_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022591 (BR83_TS5_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022592 (BR83_TS5_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022597 (BR83_TS6_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022598 (BR83_TS6_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022603 (BR83_TS7_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022604 (BR83_TS7_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022609 (BR83_TS8_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022610 (BR83_TS8_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022614 (BR83_TS9_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022618 (BR83_TS10_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022622 (BR83_TS11_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022626 (BR83_TS12_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-022474** (BR83_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022474.step1.purchase.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022474.step1.purchase.json>))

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
      "AccountNumber": "320417907329979758557582",
      "CardDiscretionaryBlockData": "995180196608815428069219807833548846026621311350673",
      "EncryptedPINBlockData": "F13266FED949807350D39957118FCE05D1D5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224741",
      "ApprovalNumber": "WTAM6U",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-022474.step2.reversal.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022474.step2.reversal.json>))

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
      "AccountNumber": "320417907329979758557582",
      "CardDiscretionaryBlockData": "995180196608815428069219807833548846026621311350673",
      "EncryptedPINBlockData": "0D2CB0D9764BCDBEF39EE20A28986DC451E8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224741",
      "ApprovalNumber": "WW0WQB",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-022474.step3.totals.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022474.step3.totals.json>))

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
      "HardwareVersion": "9CKCP1GM",
      "SoftwareVersion": "OIPCNOG1",
      "FirmwareVersion": "8NS7NH0R",
      "SequenceNumber": "224742",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-022474.step3.totals.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022474.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-022474 (step 3), TC-022475 (step 3), TC-022476 (step 2), TC-022512 (step 3), TC-022513 (step 3), TC-022514 (step 2), TC-022546 (step 3), TC-022547 (step 3), TC-022548 (step 2), TC-022580 (step 3), TC-022581 (step 3), TC-022582 (step 2), TC-022591 (step 3), TC-022592 (step 2), TC-022597 (step 3), TC-022598 (step 2), TC-022603 (step 3), TC-022604 (step 2), TC-022609 (step 3), TC-022610 (step 2), TC-022614 (step 2), TC-022618 (step 2), TC-022622 (step 2), TC-022626 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022462**<br>**Test case IDs:** TC-022462, TC-022502, TC-022535, TC-022569<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022462** (BR83_TS1_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-022502 (BR83_TS2_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022535 (BR83_TS3_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022569 (BR83_TS4_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-022462** (BR83_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022462.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022462.json>))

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
      "AccountNumber": "201627751208914899955909",
      "CardDiscretionaryBlockData": "229458012125147282212285345357885730197140571925889",
      "EncryptedPINBlockData": "1FBE7E3DB31B6A3F04EF59DCCA3AE670A15C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224621",
      "ApprovalNumber": "ZE3C49",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5385158459",
      "WICDiscountAmount": "0000000000000000000000000000000064524684",  // ❌ ACTUAL "0000000000000000000000000000000064524684" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "79Z6N5F5ZXKW63GCEKBKC1BXMBEQ9SNZ5TQY8WGO23808NX32PMUX9CD9RYPYBI2EHXHNN6Q5KS97ILRKSW8A8EJXP73XN4JQWMULUCX5NXRYXSXVIZAULU4LRK5279IZ8Q8HN44HYAFQIYYX2S4NIP09M91K3NU5GFU508W9IAPDLSSLPYO2NUY6QKZKGADJ9IF85OTZ3ZQZR4I302S98NAKNN0638GPC0V0L3RY5M0676CZYYWD4HM19LDZPU1FP2BFBGDZPNLGYUWX1XTOCKBTF5J62SVS20RRDW21WAG81AJGZY3VCAKGDTIIBO5C1Q0A82PHPQRM4PCRGBCRCQ60O7HEGTA4SXOY589GF136SPA2P8899PI6C1I559DIWD8L85FNW2R1TPF6EC4152BEUWBJB9YHKCMHEBWDH9YADUELGROPTN3VJWECFO7LO7GT5B201ZJHIQAG76GBK5U27RJZRTSQWJYO6HL5KUREN2OYSJGBE2WXBYDUQGICR18QYVOVQIPICSVKR0QD2UIIOLYKCYF9YC4WUTG28Z2YBE53NNZUXPT2KNM3TZMSNS07VW4W4S77ER8L4V7D4JMDNSLY5XQGPT808H11ZGDCSNNNB7O2PUBEAK1NZIGEVSFD9XKU45T6BNCAOSUC8V4O8Z8JTZ6ZK1WAI5G14HQONGLZ335DKT4DEY1FC855SR17TAPX8RQB6GQO5DBRPZ3B63RWPBZMJ94I1ZM4V8DSOKIYJ28FHQGB6TBGI7FCZE90C5RAX7SXTB4U6LNJX5PIBH62FG8QW9FLVYLZEGEEYV94SUYQSECKE5ZIEWU2DALBU95KHZXDFPWWRDWHW27QZ4WHMU1B7DQTVJCFGI1Z3PDDZC2SVB5ZFC1HKKHNRMGFABHZZP9J9DYZUIQAEADSEH4S6C5W2DACX8RFOJXTY7WY4PU33N43ZQJSWGISAC5VGM2N42XXRG8MX86V4QHUTMQC2RTWWU7XLR0K1CKZESNKBVOYHGVQYFLG3U465MJB3UFF56801FJM17IASIG8DJ949FCB8R6TUTPCASQQ1B1BAA07HQZTF9LABX0VPCMS1NSJFKZ793ZO5TDZLTZ273JKYI5H0QWMNTJ2EIS9734FS0HO2S2I3CZLDMCKYJY9KWAZ62I2YHVNIOP2C9VYPOA99R34JEF0LZCITEFEZC82CMG9S1YCPAC4NWXIN3RBS47OQT8LLT8DV3K100GSB8RAE6IVGO70GZJ08KRKWBU9AB6SNELYF92W0Y8M6UMLW4YBKSKMGVK2GOT0D9L1M5Z5U0U8VHW8O99C6LBGWGVZHWL907QY3NW4CSS32DPT7FSEJ6QA950F0YNO2KNR72MBEDFZ6HNEFAU4VIWXMRD658Q4MOBL3N2K8IXNCS83GMGZTFKS7ODQKNVJ3IC4VNNVR64F5J7JPD7HQB4IDAX6I8DNAE41CO7QQZCJV8TOYN72GQSCHFTPSAJCBP3R5SDUPBHMPL38ICG9OJQIHDHHR1RM85RL77BAYKJ4RL8AI2HH96TU428QQ1YTMLN8UXNRT9JPR7DJ1WZK8C35GZK41PILZ1K09JUHBJPWLGU7DW9L56MRXQBY0Z60MM2XUHRRZ5HERY6QD8U4JWIGPOP6KKA3XM7CV9Q9FW6QNZCTN7JAX63IFYP2ZBIYRUKCVN541RHFZTPMM64M7F4M6P2FQP1FETRKJZBDS3OGI8LA8E2WPBMB63HQMH3KFK8HQ8GMZF169U94B5FGBBIPC3U3LJJ400B5NZ7GBTZFQ82O5DVTZ66WDOH9SU5M10PLBLHK2J4RQPVY2HE0JFIZ25YQ2LTKF9DMW9ATT4685QDHDQU83COSUZLICGNY46DCW507318AR0FKYOZXN2EXWC4XXQMZA9UONUNE1UERNVZ1AK13BELZ3MHXCR6RGPS628AT8JI9K1XABS9TD5BY2YD9MC44ONWGJEDK4BHKY1V6URIURVBVDMNQX54R1KEMO8Y7GE2O10BD5RJ9PNMFMCSUDCKBD4KI0043VDGX47TB9JO14RC2IXE7KXY47O730XKBX5KSA5Z7145OU1HDRQA4HCV39G8734UYHW4DD9JE3CRHXCF18OK62YOG2NCVBFBK5IYL4BYFZ47F5APHWO195L7KACK9G2YW1DZUWNMCWL5SCX4CLQCJUZBZ01Q6NZYORBGJ19MFBRE65SJTGGLGFC7WIWCNCICZVFO9AD4AXSGHFKJRKTLMME2MOYP7FOGB704HIABE98QFK2FW2CTOBH8MJYXPCG376FZD88KNK4ALSPEYB0EK2ZE8WSXNNR2UQ7O8SLSF6YF8F5UA03L77P1WH839NY8QU2JJJOMJCXJ3K3AL1R24UDL5032IFQ5DWH4P1PH29J241LR0QGKZKFP3E6S9G00JY3OKOOX8Q563W9SHAXFWKWL8JGL54CDGTO5KYWCPKTE60XO5XEGFLMDSFG8W6XXQ4HBN88G6NS9DDI9BL2FZANJK3OZYKQ304II583V3N7F7KCDMTZD8T992HAHC3QC2TC59OV0D8NYR9JGXZD7HKQI8IP61GLOWYKB4742QRP321QDYVH8CAPO2O5NZN7I59WFAI7RWCKQC0ET4M6L09LQ5RTMEWY8FBKTDA88O80UQ5XB2S1AZ1CMJCBHM8UEJB3JRBGXOQA8OWGW1X1PZBXBDRB9TEP2QFWH9HBA2AWE2FZJDHEG5PNEHEPZ2BPATY347DILNBWGCKEM6IUZBZ4PDLOUBISH64Z36SH6DRIK6Q26ZP123H1RDWYZQ7YLP0AU3ZI14S6OL5G2LLJGVDL2DVVV3AGOOQOMGHUEXYTV06PDBBXJO5XYDIH0LDWJZUDAWB86JNRCHWPGYC4V84X3VB4B8UVDMJRLPLAUBVO92M6GM35OHAAPVI2YCM4ZEZ0FTTGF1NDQGWIJZTW1W3C440X6HYXOWD5R7JX62TJLY6MMAC12136YXWK6V",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000064524684` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-022462.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022462.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000039457620</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-022502</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000064262686</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-022535</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000064524684</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-022462</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000070410451</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-022569</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022462**<br>**Test case IDs:** TC-022462, TC-022502, TC-022535, TC-022569<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022462** (BR83_TS1_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-022502 (BR83_TS2_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022535 (BR83_TS3_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-022569 (BR83_TS4_TC11) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-022462** (BR83_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022462.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022462.json>))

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
      "AccountNumber": "201627751208914899955909",
      "CardDiscretionaryBlockData": "229458012125147282212285345357885730197140571925889",
      "EncryptedPINBlockData": "1FBE7E3DB31B6A3F04EF59DCCA3AE670A15C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224621",
      "ApprovalNumber": "ZE3C49",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5385158459",
      "WICDiscountAmount": "0000000000000000000000000000000064524684",
      "WICProductData": "79Z6N5F5ZXKW63GCEKBKC1BXMBEQ9SNZ5TQY8WGO23808NX32PMUX9CD9RYPYBI2EHXHNN6Q5KS97ILRKSW8A8EJXP73XN4JQWMULUCX5NXRYXSXVIZAULU4LRK5279IZ8Q8HN44HYAFQIYYX2S4NIP09M91K3NU5GFU508W9IAPDLSSLPYO2NUY6QKZKGADJ9IF85OTZ3ZQZR4I302S98NAKNN0638GPC0V0L3RY5M0676CZYYWD4HM19LDZPU1FP2BFBGDZPNLGYUWX1XTOCKBTF5J62SVS20RRDW21WAG81AJGZY3VCAKGDTIIBO5C1Q0A82PHPQRM4PCRGBCRCQ60O7HEGTA4SXOY589GF136SPA2P8899PI6C1I559DIWD8L85FNW2R1TPF6EC4152BEUWBJB9YHKCMHEBWDH9YADUELGROPTN3VJWECFO7LO7GT5B201ZJHIQAG76GBK5U27RJZRTSQWJYO6HL5KUREN2OYSJGBE2WXBYDUQGICR18QYVOVQIPICSVKR0QD2UIIOLYKCYF9YC4WUTG28Z2YBE53NNZUXPT2KNM3TZMSNS07VW4W4S77ER8L4V7D4JMDNSLY5XQGPT808H11ZGDCSNNNB7O2PUBEAK1NZIGEVSFD9XKU45T6BNCAOSUC8V4O8Z8JTZ6ZK1WAI5G14HQONGLZ335DKT4DEY1FC855SR17TAPX8RQB6GQO5DBRPZ3B63RWPBZMJ94I1ZM4V8DSOKIYJ28FHQGB6TBGI7FCZE90C5RAX7SXTB4U6LNJX5PIBH62FG8QW9FLVYLZEGEEYV94SUYQSECKE5ZIEWU2DALBU95KHZXDFPWWRDWHW27QZ4WHMU1B7DQTVJCFGI1Z3PDDZC2SVB5ZFC1HKKHNRMGFABHZZP9J9DYZUIQAEADSEH4S6C5W2DACX8RFOJXTY7WY4PU33N43ZQJSWGISAC5VGM2N42XXRG8MX86V4QHUTMQC2RTWWU7XLR0K1CKZESNKBVOYHGVQYFLG3U465MJB3UFF56801FJM17IASIG8DJ949FCB8R6TUTPCASQQ1B1BAA07HQZTF9LABX0VPCMS1NSJFKZ793ZO5TDZLTZ273JKYI5H0QWMNTJ2EIS9734FS0HO2S2I3CZLDMCKYJY9KWAZ62I2YHVNIOP2C9VYPOA99R34JEF0LZCITEFEZC82CMG9S1YCPAC4NWXIN3RBS47OQT8LLT8DV3K100GSB8RAE6IVGO70GZJ08KRKWBU9AB6SNELYF92W0Y8M6UMLW4YBKSKMGVK2GOT0D9L1M5Z5U0U8VHW8O99C6LBGWGVZHWL907QY3NW4CSS32DPT7FSEJ6QA950F0YNO2KNR72MBEDFZ6HNEFAU4VIWXMRD658Q4MOBL3N2K8IXNCS83GMGZTFKS7ODQKNVJ3IC4VNNVR64F5J7JPD7HQB4IDAX6I8DNAE41CO7QQZCJV8TOYN72GQSCHFTPSAJCBP3R5SDUPBHMPL38ICG9OJQIHDHHR1RM85RL77BAYKJ4RL8AI2HH96TU428QQ1YTMLN8UXNRT9JPR7DJ1WZK8C35GZK41PILZ1K09JUHBJPWLGU7DW9L56MRXQBY0Z60MM2XUHRRZ5HERY6QD8U4JWIGPOP6KKA3XM7CV9Q9FW6QNZCTN7JAX63IFYP2ZBIYRUKCVN541RHFZTPMM64M7F4M6P2FQP1FETRKJZBDS3OGI8LA8E2WPBMB63HQMH3KFK8HQ8GMZF169U94B5FGBBIPC3U3LJJ400B5NZ7GBTZFQ82O5DVTZ66WDOH9SU5M10PLBLHK2J4RQPVY2HE0JFIZ25YQ2LTKF9DMW9ATT4685QDHDQU83COSUZLICGNY46DCW507318AR0FKYOZXN2EXWC4XXQMZA9UONUNE1UERNVZ1AK13BELZ3MHXCR6RGPS628AT8JI9K1XABS9TD5BY2YD9MC44ONWGJEDK4BHKY1V6URIURVBVDMNQX54R1KEMO8Y7GE2O10BD5RJ9PNMFMCSUDCKBD4KI0043VDGX47TB9JO14RC2IXE7KXY47O730XKBX5KSA5Z7145OU1HDRQA4HCV39G8734UYHW4DD9JE3CRHXCF18OK62YOG2NCVBFBK5IYL4BYFZ47F5APHWO195L7KACK9G2YW1DZUWNMCWL5SCX4CLQCJUZBZ01Q6NZYORBGJ19MFBRE65SJTGGLGFC7WIWCNCICZVFO9AD4AXSGHFKJRKTLMME2MOYP7FOGB704HIABE98QFK2FW2CTOBH8MJYXPCG376FZD88KNK4ALSPEYB0EK2ZE8WSXNNR2UQ7O8SLSF6YF8F5UA03L77P1WH839NY8QU2JJJOMJCXJ3K3AL1R24UDL5032IFQ5DWH4P1PH29J241LR0QGKZKFP3E6S9G00JY3OKOOX8Q563W9SHAXFWKWL8JGL54CDGTO5KYWCPKTE60XO5XEGFLMDSFG8W6XXQ4HBN88G6NS9DDI9BL2FZANJK3OZYKQ304II583V3N7F7KCDMTZD8T992HAHC3QC2TC59OV0D8NYR9JGXZD7HKQI8IP61GLOWYKB4742QRP321QDYVH8CAPO2O5NZN7I59WFAI7RWCKQC0ET4M6L09LQ5RTMEWY8FBKTDA88O80UQ5XB2S1AZ1CMJCBHM8UEJB3JRBGXOQA8OWGW1X1PZBXBDRB9TEP2QFWH9HBA2AWE2FZJDHEG5PNEHEPZ2BPATY347DILNBWGCKEM6IUZBZ4PDLOUBISH64Z36SH6DRIK6Q26ZP123H1RDWYZQ7YLP0AU3ZI14S6OL5G2LLJGVDL2DVVV3AGOOQOMGHUEXYTV06PDBBXJO5XYDIH0LDWJZUDAWB86JNRCHWPGYC4V84X3VB4B8UVDMJRLPLAUBVO92M6GM35OHAAPVI2YCM4ZEZ0FTTGF1NDQGWIJZTW1W3C440X6HYXOWD5R7JX62TJLY6MMAC12136YXWK6V",  // ❌ ACTUAL "79Z6N5F5ZXKW63GCEKBKC1BXMBEQ9SNZ5TQY8WGO23808NX32PMUX9CD9RYPYBI2EHXHNN6Q5KS97ILRKSW8A8EJXP73XN4JQWMULUCX5NXRYXSXVIZAULU4LRK5279IZ8Q8HN44HYAFQIYYX2S4NIP09M91K3NU5GFU508W9IAPDLSSLPYO2NUY6QKZKGADJ9IF85OTZ3ZQZR4I302S98NAKNN0638GPC0V0L3RY5M0676CZYYWD4HM19LDZPU1FP2BFBGDZPNLGYUWX1XTOCKBTF5J62SVS20RRDW21WAG81AJGZY3VCAKGDTIIBO5C1Q0A82PHPQRM4PCRGBCRCQ60O7HEGTA4SXOY589GF136SPA2P8899PI6C1I559DIWD8L85FNW2R1TPF6EC4152BEUWBJB9YHKCMHEBWDH9YADUELGROPTN3VJWECFO7LO7GT5B201ZJHIQAG76GBK5U27RJZRTSQWJYO6HL5KUREN2OYSJGBE2WXBYDUQGICR18QYVOVQIPICSVKR0QD2UIIOLYKCYF9YC4WUTG28Z2YBE53NNZUXPT2KNM3TZMSNS07VW4W4S77ER8L4V7D4JMDNSLY5XQGPT808H11ZGDCSNNNB7O2PUBEAK1NZIGEVSFD9XKU45T6BNCAOSUC8V4O8Z8JTZ6ZK1WAI5G14HQONGLZ335DKT4DEY1FC855SR17TAPX8RQB6GQO5DBRPZ3B63RWPBZMJ94I1ZM4V8DSOKIYJ28FHQGB6TBGI7FCZE90C5RAX7SXTB4U6LNJX5PIBH62FG8QW9FLVYLZEGEEYV94SUYQSECKE5ZIEWU2DALBU95KHZXDFPWWRDWHW27QZ4WHMU1B7DQTVJCFGI1Z3PDDZC2SVB5ZFC1HKKHNRMGFABHZZP9J9DYZUIQAEADSEH4S6C5W2DACX8RFOJXTY7WY4PU33N43ZQJSWGISAC5VGM2N42XXRG8MX86V4QHUTMQC2RTWWU7XLR0K1CKZESNKBVOYHGVQYFLG3U465MJB3UFF56801FJM17IASIG8DJ949FCB8R6TUTPCASQQ1B1BAA07HQZTF9LABX0VPCMS1NSJFKZ793ZO5TDZLTZ273JKYI5H0QWMNTJ2EIS9734FS0HO2S2I3CZLDMCKYJY9KWAZ62I2YHVNIOP2C9VYPOA99R34JEF0LZCITEFEZC82CMG9S1YCPAC4NWXIN3RBS47OQT8LLT8DV3K100GSB8RAE6IVGO70GZJ08KRKWBU9AB6SNELYF92W0Y8M6UMLW4YBKSKMGVK2GOT0D9L1M5Z5U0U8VHW8O99C6LBGWGVZHWL907QY3NW4CSS32DPT7FSEJ6QA950F0YNO2KNR72MBEDFZ6HNEFAU4VIWXMRD658Q4MOBL3N2K8IXNCS83GMGZTFKS7ODQKNVJ3IC4VNNVR64F5J7JPD7HQB4IDAX6I8DNAE41CO7QQZCJV8TOYN72GQSCHFTPSAJCBP3R5SDUPBHMPL38ICG9OJQIHDHHR1RM85RL77BAYKJ4RL8AI2HH96TU428QQ1YTMLN8UXNRT9JPR7DJ1WZK8C35GZK41PILZ1K09JUHBJPWLGU7DW9L56MRXQBY0Z60MM2XUHRRZ5HERY6QD8U4JWIGPOP6KKA3XM7CV9Q9FW6QNZCTN7JAX63IFYP2ZBIYRUKCVN541RHFZTPMM64M7F4M6P2FQP1FETRKJZBDS3OGI8LA8E2WPBMB63HQMH3KFK8HQ8GMZF169U94B5FGBBIPC3U3LJJ400B5NZ7GBTZFQ82O5DVTZ66WDOH9SU5M10PLBLHK2J4RQPVY2HE0JFIZ25YQ2LTKF9DMW9ATT4685QDHDQU83COSUZLICGNY46DCW507318AR0FKYOZXN2EXWC4XXQMZA9UONUNE1UERNVZ1AK13BELZ3MHXCR6RGPS628AT8JI9K1XABS9TD5BY2YD9MC44ONWGJEDK4BHKY1V6URIURVBVDMNQX54R1KEMO8Y7GE2O10BD5RJ9PNMFMCSUDCKBD4KI0043VDGX47TB9JO14RC2IXE7KXY47O730XKBX5KSA5Z7145OU1HDRQA4HCV39G8734UYHW4DD9JE3CRHXCF18OK62YOG2NCVBFBK5IYL4BYFZ47F5APHWO195L7KACK9G2YW1DZUWNMCWL5SCX4CLQCJUZBZ01Q6NZYORBGJ19MFBRE65SJTGGLGFC7WIWCNCICZVFO9AD4AXSGHFKJRKTLMME2MOYP7FOGB704HIABE98QFK2FW2CTOBH8MJYXPCG376FZD88KNK4ALSPEYB0EK2ZE8WSXNNR2UQ7O8SLSF6YF8F5UA03L77P1WH839NY8QU2JJJOMJCXJ3K3AL1R24UDL5032IFQ5DWH4P1PH29J241LR0QGKZKFP3E6S9G00JY3OKOOX8Q563W9SHAXFWKWL8JGL54CDGTO5KYWCPKTE60XO5XEGFLMDSFG8W6XXQ4HBN88G6NS9DDI9BL2FZANJK3OZYKQ304II583V3N7F7KCDMTZD8T992HAHC3QC2TC59OV0D8NYR9JGXZD7HKQI8IP61GLOWYKB4742QRP321QDYVH8CAPO2O5NZN7I59WFAI7RWCKQC0ET4M6L09LQ5RTMEWY8FBKTDA88O80UQ5XB2S1AZ1CMJCBHM8UEJB3JRBGXOQA8OWGW1X1PZBXBDRB9TEP2QFWH9HBA2AWE2FZJDHEG5PNEHEPZ2BPATY347DILNBWGCKEM6IUZBZ4PDLOUBISH64Z36SH6DRIK6Q26ZP123H1RDWYZQ7YLP0AU3ZI14S6OL5G2LLJGVDL2DVVV3AGOOQOMGHUEXYTV06PDBBXJO5XYDIH0LDWJZUDAWB86JNRCHWPGYC4V84X3VB4B8UVDMJRLPLAUBVO92M6GM35OHAAPVI2YCM4ZEZ0FTTGF1NDQGWIJZTW1W3C440X6HYXOWD5R7JX62TJLY6MMAC12136YXWK6V" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `79Z6N5F5ZXKW63GCEKBKC1BXMBEQ9SNZ5TQY8WGO23808NX32PMUX9CD9RYPYBI2EHXHNN6Q5KS97ILRKSW8A8EJXP73XN4JQWMULUCX5NXRYXSXVIZAULU4LRK5279IZ8Q8HN44HYAFQIYYX2S4NIP09M91K3NU5GFU508W9IAPDLSSLPYO2NUY6QKZKGADJ9IF85OTZ3ZQZR4I302S98NAKNN0638GPC0V0L3RY5M0676CZYYWD4HM19LDZPU1FP2BFBGDZPNLGYUWX1XTOCKBTF5J62SVS20RRDW21WAG81AJGZY3VCAKGDTIIBO5C1Q0A82PHPQRM4PCRGBCRCQ60O7HEGTA4SXOY589GF136SPA2P8899PI6C1I559DIWD8L85FNW2R1TPF6EC4152BEUWBJB9YHKCMHEBWDH9YADUELGROPTN3VJWECFO7LO7GT5B201ZJHIQAG76GBK5U27RJZRTSQWJYO6HL5KUREN2OYSJGBE2WXBYDUQGICR18QYVOVQIPICSVKR0QD2UIIOLYKCYF9YC4WUTG28Z2YBE53NNZUXPT2KNM3TZMSNS07VW4W4S77ER8L4V7D4JMDNSLY5XQGPT808H11ZGDCSNNNB7O2PUBEAK1NZIGEVSFD9XKU45T6BNCAOSUC8V4O8Z8JTZ6ZK1WAI5G14HQONGLZ335DKT4DEY1FC855SR17TAPX8RQB6GQO5DBRPZ3B63RWPBZMJ94I1ZM4V8DSOKIYJ28FHQGB6TBGI7FCZE90C5RAX7SXTB4U6LNJX5PIBH62FG8QW9FLVYLZEGEEYV94SUYQSECKE5ZIEWU2DALBU95KHZXDFPWWRDWHW27QZ4WHMU1B7DQTVJCFGI1Z3PDDZC2SVB5ZFC1HKKHNRMGFABHZZP9J9DYZUIQAEADSEH4S6C5W2DACX8RFOJXTY7WY4PU33N43ZQJSWGISAC5VGM2N42XXRG8MX86V4QHUTMQC2RTWWU7XLR0K1CKZESNKBVOYHGVQYFLG3U465MJB3UFF56801FJM17IASIG8DJ949FCB8R6TUTPCASQQ1B1BAA07HQZTF9LABX0VPCMS1NSJFKZ793ZO5TDZLTZ273JKYI5H0QWMNTJ2EIS9734FS0HO2S2I3CZLDMCKYJY9KWAZ62I2YHVNIOP2C9VYPOA99R34JEF0LZCITEFEZC82CMG9S1YCPAC4NWXIN3RBS47OQT8LLT8DV3K100GSB8RAE6IVGO70GZJ08KRKWBU9AB6SNELYF92W0Y8M6UMLW4YBKSKMGVK2GOT0D9L1M5Z5U0U8VHW8O99C6LBGWGVZHWL907QY3NW4CSS32DPT7FSEJ6QA950F0YNO2KNR72MBEDFZ6HNEFAU4VIWXMRD658Q4MOBL3N2K8IXNCS83GMGZTFKS7ODQKNVJ3IC4VNNVR64F5J7JPD7HQB4IDAX6I8DNAE41CO7QQZCJV8TOYN72GQSCHFTPSAJCBP3R5SDUPBHMPL38ICG9OJQIHDHHR1RM85RL77BAYKJ4RL8AI2HH96TU428QQ1YTMLN8UXNRT9JPR7DJ1WZK8C35GZK41PILZ1K09JUHBJPWLGU7DW9L56MRXQBY0Z60MM2XUHRRZ5HERY6QD8U4JWIGPOP6KKA3XM7CV9Q9FW6QNZCTN7JAX63IFYP2ZBIYRUKCVN541RHFZTPMM64M7F4M6P2FQP1FETRKJZBDS3OGI8LA8E2WPBMB63HQMH3KFK8HQ8GMZF169U94B5FGBBIPC3U3LJJ400B5NZ7GBTZFQ82O5DVTZ66WDOH9SU5M10PLBLHK2J4RQPVY2HE0JFIZ25YQ2LTKF9DMW9ATT4685QDHDQU83COSUZLICGNY46DCW507318AR0FKYOZXN2EXWC4XXQMZA9UONUNE1UERNVZ1AK13BELZ3MHXCR6RGPS628AT8JI9K1XABS9TD5BY2YD9MC44ONWGJEDK4BHKY1V6URIURVBVDMNQX54R1KEMO8Y7GE2O10BD5RJ9PNMFMCSUDCKBD4KI0043VDGX47TB9JO14RC2IXE7KXY47O730XKBX5KSA5Z7145OU1HDRQA4HCV39G8734UYHW4DD9JE3CRHXCF18OK62YOG2NCVBFBK5IYL4BYFZ47F5APHWO195L7KACK9G2YW1DZUWNMCWL5SCX4CLQCJUZBZ01Q6NZYORBGJ19MFBRE65SJTGGLGFC7WIWCNCICZVFO9AD4AXSGHFKJRKTLMME2MOYP7FOGB704HIABE98QFK2FW2CTOBH8MJYXPCG376FZD88KNK4ALSPEYB0EK2ZE8WSXNNR2UQ7O8SLSF6YF8F5UA03L77P1WH839NY8QU2JJJOMJCXJ3K3AL1R24UDL5032IFQ5DWH4P1PH29J241LR0QGKZKFP3E6S9G00JY3OKOOX8Q563W9SHAXFWKWL8JGL54CDGTO5KYWCPKTE60XO5XEGFLMDSFG8W6XXQ4HBN88G6NS9DDI9BL2FZANJK3OZYKQ304II583V3N7F7KCDMTZD8T992HAHC3QC2TC59OV0D8NYR9JGXZD7HKQI8IP61GLOWYKB4742QRP321QDYVH8CAPO2O5NZN7I59WFAI7RWCKQC0ET4M6L09LQ5RTMEWY8FBKTDA88O80UQ5XB2S1AZ1CMJCBHM8UEJB3JRBGXOQA8OWGW1X1PZBXBDRB9TEP2QFWH9HBA2AWE2FZJDHEG5PNEHEPZ2BPATY347DILNBWGCKEM6IUZBZ4PDLOUBISH64Z36SH6DRIK6Q26ZP123H1RDWYZQ7YLP0AU3ZI14S6OL5G2LLJGVDL2DVVV3AGOOQOMGHUEXYTV06PDBBXJO5XYDIH0LDWJZUDAWB86JNRCHWPGYC4V84X3VB4B8UVDMJRLPLAUBVO92M6GM35OHAAPVI2YCM4ZEZ0FTTGF1NDQGWIJZTW1W3C440X6HYXOWD5R7JX62TJLY6MMAC12136YXWK6V` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with '79Z6'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-022462.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022462.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>2V4HVL2F21MQE30U9DDVSGQQ38H4N5I7LCOK6QI876K82DDQHOH4SZM81YEHNMEK046GW90C25D0PD0GIDWFPAZ2GOERB387AVPMFT30HQQXP6SG4DOHNLH7WNZBQ3S24UCOY6VL37O9AK7DT8KIVB7613OVE6DC4ZJEF4KBOD4CETXKE990RFR8ZNHYC8EKR878W0ZWDNMARJTJ85VKIDX6GP0KIZSTPFNNXF4LFXWNG8YV0MHZ85QL31PT0WEVWJ7Y0AJDC684J162NY544EI7Z3K5SZYU3T3J5JYGS3OUOH9EKCDBC16NTP20MNMVAH31RJ9TNYCRBL4W2MBOQTW3PQZOJQSSI27XBXCSFFGGACMEUMOIS3SP7H0X7X5T6ECFOXHSLAFMCKRV8X64K0IGYJUSQT1GASRF8ZXV7YNOEP4TV4H21XHJI3ETF0FL5TCE4A3GZ7JVJWF2H97VDF1TH9CRHO70A2DHOBE90BHVTRXCBLD8W7SEFWT7RMFHM3GCA1KSR5UGOHRDWT3TCKBBXLKWDBQMWXM0XBGARV1I53DSC3E8AKTHE4UYGL679K1YDSVFN21KGT5LWLXQT6KWGUD67YBVLJ7Q7W2DF0IM170ZNA0ZBPEBMX21H2UHLPDL5TQABHP9TGS8P800JH9PIT0DUGLT95XBJL6DG9YDCMZKV4EAILRJK346GDJAAPASIC3O1BOJVAAM9AKESAM3AENR264PTDLAF7WVE7VSSAYH324DN0ZLB96POZVP8XJB8M4WCULT9EGXEB3TK42KBHDS7NZ84K9M6Q6LIGGY3G3XV01J9BDAHCTYCXPVB00S2N57HG8JQUWUL96HXXUH79B2H5MIGESBU5DSJHE65JY2D1W4M6RAOJZB8XRSYGZ3PDTIXT63BDTNK4NWO2OYLG70XXHXBJID6X64ADCFEM1S9CIZEDS7E5VVVS82AMXCTHD8YY7EC79XNI0D5S103TJK1EMNU9QOLIBU22UIIOP4KFST9CA3SAHQUNPLHFO07LCFI4NSMM1HPXGC17H6QNM6WHDYQAJ4DYKHT7JCI1B123FQKCP1426PJJWHJUJQCIK73P32I34I3RNUESKPIFIX3JYYLKHDHEAHXE5AHQY5CH22ZJYVOL7VFGKWGJZXV3UREJIAMX9TYMXDD1WSC1NLKWFLNL4IHPP1Z68A94F00BZBVQUTC463GV6EBP4B29X689RKCS82MVTIVOOGK27QLJL29AJZ3I0N7R2AOLE13VOCG22JHVMG3W0HAXV7V9VSGVXF4TA6HDMCI21YOHRNKZEYO39FNL678LLFCX8X635S6DYDAITEPX383N13J4773AWZBMQQTAKQI77IUYFDM2BZEXTKHBP7Q2QU4M0OC1HS7K7U3IPSH82B7FA7V1WAW6FYJXWQR04HEXG2PQ28M21CEG4DRVIR8RNTNY0HRV8LWYFX7KUJ495WOY7EYNMB9S25O1UIXTREOXMMFXJHCBXAKRZ79LIE6Z1BZZLLB8RO17YD2M0T1JA5S2210S2X45MX99MNSD46FKZV7VQDTWO1Q61CMQZQ7W7H88NMS283QVJ95DOS3NFIDDDMI3Y3LIOKAX8JAH47OU8RSVEA1ENBVKA8KM8M4JKAP4VQMBHL34ZZ2UFEVVMBT5VF8Y20QHOT008VCS5ZFUOAAFFLM6E324OOEH43MQ77M06COIPOPYSG6A2D4SVVNVE6EE9UXRNOMEXEWAVJTDDG3IBZ4N24QGKD07AQJXD3D9E8K03029HQ39Q6AHBHIUFJJ78EBK62TTMH79BPE0TMUUP8FPCZ9I4QXVTR51032YJ6XML0JMK5XG2P2RQMCM1UKDFUI3VFCR0HMTABQV0RTCONT6I8HZHPFHQCXV8BBHTJ3C9M9S8PBJGGLFTSOHRRJDD4Q8F91EO3YB99166ELUW83JVVM7KC6ZITJPPB0MIJEH1QTRZC6NW1NISFX1DTFVZC7IQCVMU4BR6N5TY96JHDD56JJSVX11HAATNKI0PZKB9TLYCG2FSF2BBA7ON7EZO2XY6MFW8P0PJN1BJPTS93XBJEK714WWR2XFZOLU5LHEKH9D1QVLQALK7OS0BPTFC1H3OSXS8SSOIY2GZI16ZTNO0G5N7I1A7IUCOOFERFEXKXQRA3ZE9EIH80HQ9GJW2XJ8KQEMXUFP25HB7JPBFFI6JCB9KHZMU52XKQB86QVK2VLFBNFPIHIH8I9K7ZSXDDJGKJC4L99APZZO1ZRAJXOEEPX6FDML2CFSMJYKCP33MH3A0K8S6ESYSFQWAT2ZCSHN7WJNXWCDZKF3BCY39CS72OS36HBOSADW7WS8CKRCADVRWYW704X9UPTLPRZWNTRM1J5FXDYSIXQHAI2IWB6W0MP7HGVDS1RLB6K78BA8OLJCNCR69427AC1AHB0A33BJHXI3M7H9Z1N0X5NGZ1D1A5SSFAW50AGGHB8MODBLSOFGAKIKY9IY9XKDW4KHCKSX3M449U2W1GF0X9FJJ7AZ8A235FUOB9493F4LKLFWTYA5EB8I0CDREQ5XW78L3O0MDAH250C50EWVB5A6B3GWJTO1S50S6KZMIRXPU4X3TJAXZ8VO2NTSTHNULUKINFR29PMO4BDU1XMM1CWFR6EDUOCQYF0LP6260K5ZCJMGQEIAXVAEMYI8ACRF945SQBQ42S4BVE9FLDUOJQU6V5NE1MGSOFAW7CH9UYIS3TKBO913QADBBEW85IYON30BYW1UET6AK6Z0ELJI0C8YJRC1ZWDUT4KWERVNMQLDXHF09CQL1AOER4ON7UGTAZRMZ6WMYZNT94R30KH3W8AKX7NNYWQ28GF7TRCUST018JRXA5FN2RQ6ZU10O7XK1V5JBLC13TDSY2QFZXDL154QAOX9BCQ1ZMEJ2INB5VLZCCJPQPCWRUF4OQ04MF4OYY4JOWG4GTBZVY969Y40MD7OOP168D7D0HXM9ZV93CQT05IQ3HN3KRG</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-022502</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>79Z6N5F5ZXKW63GCEKBKC1BXMBEQ9SNZ5TQY8WGO23808NX32PMUX9CD9RYPYBI2EHXHNN6Q5KS97ILRKSW8A8EJXP73XN4JQWMULUCX5NXRYXSXVIZAULU4LRK5279IZ8Q8HN44HYAFQIYYX2S4NIP09M91K3NU5GFU508W9IAPDLSSLPYO2NUY6QKZKGADJ9IF85OTZ3ZQZR4I302S98NAKNN0638GPC0V0L3RY5M0676CZYYWD4HM19LDZPU1FP2BFBGDZPNLGYUWX1XTOCKBTF5J62SVS20RRDW21WAG81AJGZY3VCAKGDTIIBO5C1Q0A82PHPQRM4PCRGBCRCQ60O7HEGTA4SXOY589GF136SPA2P8899PI6C1I559DIWD8L85FNW2R1TPF6EC4152BEUWBJB9YHKCMHEBWDH9YADUELGROPTN3VJWECFO7LO7GT5B201ZJHIQAG76GBK5U27RJZRTSQWJYO6HL5KUREN2OYSJGBE2WXBYDUQGICR18QYVOVQIPICSVKR0QD2UIIOLYKCYF9YC4WUTG28Z2YBE53NNZUXPT2KNM3TZMSNS07VW4W4S77ER8L4V7D4JMDNSLY5XQGPT808H11ZGDCSNNNB7O2PUBEAK1NZIGEVSFD9XKU45T6BNCAOSUC8V4O8Z8JTZ6ZK1WAI5G14HQONGLZ335DKT4DEY1FC855SR17TAPX8RQB6GQO5DBRPZ3B63RWPBZMJ94I1ZM4V8DSOKIYJ28FHQGB6TBGI7FCZE90C5RAX7SXTB4U6LNJX5PIBH62FG8QW9FLVYLZEGEEYV94SUYQSECKE5ZIEWU2DALBU95KHZXDFPWWRDWHW27QZ4WHMU1B7DQTVJCFGI1Z3PDDZC2SVB5ZFC1HKKHNRMGFABHZZP9J9DYZUIQAEADSEH4S6C5W2DACX8RFOJXTY7WY4PU33N43ZQJSWGISAC5VGM2N42XXRG8MX86V4QHUTMQC2RTWWU7XLR0K1CKZESNKBVOYHGVQYFLG3U465MJB3UFF56801FJM17IASIG8DJ949FCB8R6TUTPCASQQ1B1BAA07HQZTF9LABX0VPCMS1NSJFKZ793ZO5TDZLTZ273JKYI5H0QWMNTJ2EIS9734FS0HO2S2I3CZLDMCKYJY9KWAZ62I2YHVNIOP2C9VYPOA99R34JEF0LZCITEFEZC82CMG9S1YCPAC4NWXIN3RBS47OQT8LLT8DV3K100GSB8RAE6IVGO70GZJ08KRKWBU9AB6SNELYF92W0Y8M6UMLW4YBKSKMGVK2GOT0D9L1M5Z5U0U8VHW8O99C6LBGWGVZHWL907QY3NW4CSS32DPT7FSEJ6QA950F0YNO2KNR72MBEDFZ6HNEFAU4VIWXMRD658Q4MOBL3N2K8IXNCS83GMGZTFKS7ODQKNVJ3IC4VNNVR64F5J7JPD7HQB4IDAX6I8DNAE41CO7QQZCJV8TOYN72GQSCHFTPSAJCBP3R5SDUPBHMPL38ICG9OJQIHDHHR1RM85RL77BAYKJ4RL8AI2HH96TU428QQ1YTMLN8UXNRT9JPR7DJ1WZK8C35GZK41PILZ1K09JUHBJPWLGU7DW9L56MRXQBY0Z60MM2XUHRRZ5HERY6QD8U4JWIGPOP6KKA3XM7CV9Q9FW6QNZCTN7JAX63IFYP2ZBIYRUKCVN541RHFZTPMM64M7F4M6P2FQP1FETRKJZBDS3OGI8LA8E2WPBMB63HQMH3KFK8HQ8GMZF169U94B5FGBBIPC3U3LJJ400B5NZ7GBTZFQ82O5DVTZ66WDOH9SU5M10PLBLHK2J4RQPVY2HE0JFIZ25YQ2LTKF9DMW9ATT4685QDHDQU83COSUZLICGNY46DCW507318AR0FKYOZXN2EXWC4XXQMZA9UONUNE1UERNVZ1AK13BELZ3MHXCR6RGPS628AT8JI9K1XABS9TD5BY2YD9MC44ONWGJEDK4BHKY1V6URIURVBVDMNQX54R1KEMO8Y7GE2O10BD5RJ9PNMFMCSUDCKBD4KI0043VDGX47TB9JO14RC2IXE7KXY47O730XKBX5KSA5Z7145OU1HDRQA4HCV39G8734UYHW4DD9JE3CRHXCF18OK62YOG2NCVBFBK5IYL4BYFZ47F5APHWO195L7KACK9G2YW1DZUWNMCWL5SCX4CLQCJUZBZ01Q6NZYORBGJ19MFBRE65SJTGGLGFC7WIWCNCICZVFO9AD4AXSGHFKJRKTLMME2MOYP7FOGB704HIABE98QFK2FW2CTOBH8MJYXPCG376FZD88KNK4ALSPEYB0EK2ZE8WSXNNR2UQ7O8SLSF6YF8F5UA03L77P1WH839NY8QU2JJJOMJCXJ3K3AL1R24UDL5032IFQ5DWH4P1PH29J241LR0QGKZKFP3E6S9G00JY3OKOOX8Q563W9SHAXFWKWL8JGL54CDGTO5KYWCPKTE60XO5XEGFLMDSFG8W6XXQ4HBN88G6NS9DDI9BL2FZANJK3OZYKQ304II583V3N7F7KCDMTZD8T992HAHC3QC2TC59OV0D8NYR9JGXZD7HKQI8IP61GLOWYKB4742QRP321QDYVH8CAPO2O5NZN7I59WFAI7RWCKQC0ET4M6L09LQ5RTMEWY8FBKTDA88O80UQ5XB2S1AZ1CMJCBHM8UEJB3JRBGXOQA8OWGW1X1PZBXBDRB9TEP2QFWH9HBA2AWE2FZJDHEG5PNEHEPZ2BPATY347DILNBWGCKEM6IUZBZ4PDLOUBISH64Z36SH6DRIK6Q26ZP123H1RDWYZQ7YLP0AU3ZI14S6OL5G2LLJGVDL2DVVV3AGOOQOMGHUEXYTV06PDBBXJO5XYDIH0LDWJZUDAWB86JNRCHWPGYC4V84X3VB4B8UVDMJRLPLAUBVO92M6GM35OHAAPVI2YCM4ZEZ0FTTGF1NDQGWIJZTW1W3C440X6HYXOWD5R7JX62TJLY6MMAC12136YXWK6V</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-022462</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>8TQAH5N4QGN5Q35EK8755RXZ9FSWYDEKHEZ527HGFDN8E5LXWCJV9J9LZ0W85ORCNAVQ9N57ZNSYO0INCIZC7KFPDOG7QT1RHJB83BPMUU6DIGJ1ZOZ0AZEQAX262AK1SP9UN6U94LDU3URVHCC9ARCKTV7M9PEOW3MXCO9IRFFRQGLUWO9AZC7UK3JXGUHQNN5QB87VMX4CZUSX0O0WDAFDSAFQUY2NS88SZEEBLS5391AQP9C9LUI6K7EPKRZULJWTUOKVPJ63RUER3U20A2GZICSS02TF8XV4BEM1OD0IS6R09BYAGB2RXG4UDI7H3RB9XZASY40OLU4XQCXHR5MW57Z2A4U4W1GHVXN9Z2W62RKWL2VA50QM2HV2EWLTQVBTQ09TDEIVNHO77KFP8XGZTAHXCC6QYAFIYYOCZR81KU7WE1LXUOAKP6QLLG6RFMRZCSYJCIQK95QI6CRJYHA7SAYOW75I26FYQ8Z3BTOJOR8SSSXRMKINMC6BSGGZZHYX2SVGPGY7QCKEXMNBYXZKNASD36Z59P4ICZRC11RNQ2K2DVPBZQ24Z7L2742H294XCO3AJ0AF3GBNEDW15PDXTAR8EYAR3J31OUZVB1KHVJSUUXQ8SKD0USVL0QYCCWGKNKUPRENC5ND0YO5ALX1T43ILVM31IL4RPS7KMCL3BZSEQDLL0WFGER2YGT5WZZCYJIIUULP4J95508SORHUPTP5AZ1AQRBH1VHGW8UC5LI3EFUVU9CASSK4LJBAUHXCAWODISFMPJ1S5NA1DKEBGX0WEHPJ77VCR5QUSO8TZ83WZHWVES0Y5850QOWGBF5H84ONIJWQ9M1XH80LERCBU46F5TVBKS75LHKMD6C3V2SDVHZSIBTLA6K2PUPEU7A39B3CT1KHS3LAKN0X8V05HBRE7JSB5ICMEXQA64BRL8XL28223U6G1GEH2M1PDUN7HZCT408YOBXAI0T76U3UX7BV8WONUD4B5VMGP5S5ZEQCNSRO46CR2KNKNXAEA85U55NK2P6W9E5TYWJ3NHH7T8AVCQEOYGOMVBO3D4SCH6JQEIZYCET8DNHXNAE4TT3WPZQMXV1RGT3W0JBKJIITFWBG0TKIOHOBA6TCJ886QO2MMDX0SKBOB6I25CWHYZ3O43SFY6P8SDDPY2B3EHN35D7IQ1DNN259POHPKCISUNPYR1S7LYOE6PD9PLT8JMQ6VFPHJ2TDTWXTUNKVE1SFQ60U7L4FHD8NHRCGGZUSBR3CWBJTY93X460U6JLVPSKZ87BZOOCP7148KONUEWOWF6LA6UQ8FDGHGNTO6CK97EIX4O1BNM250FBONA5FY735IPU8XSY4PY5DOBA1EVJXM0F1DALOKVKAEZIP745ABIY77PWTJ1XUJGRJQT4C4EZOKLJ5GKXP98A9MFBS1BGJEIL6J35ZSKCYH2QB9DCF6ZLH1GBRVHXTI6BSUQX63CQFR8S6GS307M33DGUJBMUL212SXAICJSOXR43CEMGG9VZMXQZKLUORE0NOUKKTRZES4C7VFA8AGBVUOPYA1LRYHBKSP1Q9Z87C9CSPMDFS7UVXLL95KNRDYLX9OCM24NMGSVBUDTUYMTQ0K0G5VWPZW790TAN03K888GNKK3GI1F5NRVMXKBZ1PROE0GFD0X2KEDTWUPP25SO32RDAXOM7KDRIU6R43GA667TOL1B9HPKCCUR8ADWHRA2CXE04DZMNFFE9LLWELRC98PUSMND8X8GMG9FL5KH3WYRAAX846Y2LO8AU70YL65948SPLPJ2EDARCAYWIS9MHF4CSRHKCP23BN161D13NN5BPM6UPZSCZP8H0OPXQDD9ZER267W6J6NPXMGBKTDLBKJA5TEJVETZ6CFR1L3EUVLC8R7JIDZ7Y0V9LMM2FMD654QCK78PTGAVK8WKJ6T78T00GMAR3EFY1679TJ4FZOVBGIC48ZWK9RAT0WCJW9SDJHK9IBVOMJHWWZP85UN7GIU4KEMPCQ9LQQ7RH3G7CPLKF8Z19XW7FNZXPWF130BRVSGUKFU8D9VA88KHB3LT57RS0JV7J9QPUIE2CJOGKL74W6MXTRN0DHHKQT64GLQHGHWBF9W9TWUBXDTFD1TCMFOR21H21M9NCX6YMT65GNOEF1K923BBKXKREXP6GDRCS8OAWBVB0IVTPZKPAVZDYZFWB6USBAP7UNCV1TN0NBQZC674SOW7KHAKA0ZQDUO60HBCYYPYRJG4L4WVKD2WLEIHIVUM01PQDXCZSEV7121OSKJ27RQTL0JML3L4216GIJN4PEX6M5WVJKOMXA7PB8YZ0OBHAV70RHFSYDMMJVD2MVS2LYFDRTMR3Z1G8T6SRSO3WY2MYW512RPE6YJ0B3BL61EYRJ4IG05TX41WQWSE5V11B7C7OQEVBXC4AGP0YYPJJ0ZRHM6SXTIP0HU5T99FH0L53CPQ171W2AEFCTAWBUKRS8KHKRBXJ87SOOO2QMX3CYSEWRHINCMZASU33ELTN8BA6P8QBX6NALN0XBOFN2WBD5PVGK8N7NVFM8116RJZULUFB3ICQBIZU8LBQWTP65NR6WYZ352EUAJA9QCWZ28GUBHD9DZCS3V2GFGYYLCPQJWECX9PFMW62O17SCYL4SZJWDXZMKLSSA8IA3C9V4TXBQ32SEAAFLBMHYYQZHVHWYLEEIRNPZIO9QSLRIUL7S4UYBCAJ8DNJMQUY8LY59AAZAXK5PZ8D3S24EBZYTOLNY84HXSEZWR4LJG0Y4I85S4UVVACESDYFWOG2Z5QKJ883F7HM9SRRACKM87I29RTYY1ZPH1ZIDXVEQWGU2E5E2M3HADBBO49EZLSCD5EYRYY70Q9PLJOBSFDR0RNKDDZAHR903JL9F7KULI0GHPX4ZLM6FWB58A1PQ1PIV8GPAXWBBM51X6DPRLJSHGZ3JPV581YEE05CHP9NS43CHFEFFF1S7JOLDIFSFF4RN32IKBVALP086AKQ3E873Q</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-022535</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>QXS3TXTAVESFF1F5CR5DZCU71M1HH9Y5GB8OWVYKPA70JD0Z30AR82WH9L95Z8A77SNBONBOOHBLPSVFSDVDQD6TNUNN8AY5F6TH2LSFXAQ911ML7ODSM97W4YROE9GVK8PYRDY2YF1MHVMM7R3H258HU1LSMMTYSDWE6P0KH8W8N5DGD4BYMAZXB9P9TR079O8A65QWNZXJUORG2AZBOTE8CW4IIVIAE4KH43MRCULK8OVMKN0FBWZJXSQUD9N8VONR4G522P8PS4GEXMMWSU0ILHS026XQ5PCXAZ9P9BNFS21AIU6AR30LBG0OGV5C692III8QTIUCZB32VIYZ980IFNESL7N45EE4CA5PHJGXEBH67DM3DGR130YWUH653KNJMC9ANC4LXD72MLHIJ8R6BGFIYP2ASCAK5BA0FCOOPULX3CAAFNU6SEM1A75IDWELNEB5834F5AS189HR2ELHIFBAHIKNGZISSBZ1OL39AHIOUYNMRAULKSDG7YICGNVLK8DTFP1LWVI8O3TPNGGD72QU2XADWCY37LD2KGT7UMQGP4WLXMHUAS6101LCC2BBA4ZDTVWWZEP7B2C4XAY3EUQTD5Y94BYF1SOYI0BASDU1GOHT20TWP4Z1JA5BXE10CS0IPB714MVJSSMBZVOMCAPTPAPB89ZSAA6AD1K6LMKSMF71TRYJY3J5GJ8JEWEVKLYN22ZUSPS0XTI9QQYBCS599SW6MGZD3ZC2ZDCB1A6UFVKFJ3CVVP32XJT20PLJVJQVJ18MUHVWKSS8DKERNFDDQZBPHLP5OXU0J8BTR63MDQH3UBBDKQUF4S7USBI0RGZY2XBPB7S78FIANQ0KIWWVU11FF8MJ8DWCU7LA2NC9QHQLY2E0Y9QDPYQQM1AZTQII7HV4RTRBROQT3YL1J6CSQ9UK46WO2ZKK5571MHXTO0GC10HSFIRN40B536EG7XXT3UFIDYHTYG5APAURQWCY2OFD2Z9LJQJCS4WLKD5GD33G447Y75SDU28TIAY51TXD3PHA8QT64YPJ6265MSQSERFKGQQBN6OLOY7QC35G9LFS0M6PER2D9LEVU1IT24D79RHO38PAFAVW6PYRRY2EYXJ7F4W838JA9A6IH0XCSU6AIOGGFSHO9AVUASZAZEKNI8O6830IGZZMN1QXE8962V320OT7L3BO2KS3TNCVPJ7JD2F3ZDV9IH92K4S0H0YT38A7KLWEIBRBAFT2DJRAKYT3JJHKJ5A95QBCKA5IIT48F2IGB0P0PH4JP8E16ATVFP5HI06AZB5BBEW5YY8FT7XIBJBADI65T0TNXPKKARYVUDV1Z5ESILCFGF0T1X5V04KNZM0XB9D4FPSF9SI1LCR0CDRE6GYEA1QU03R02JSIMP0JCJVA76G73VWJAVSBUDABGHZSZRTI0LPL4ZNVTRY2N0ZA9OWG5FYEBBX5VKCIIQNMPY7I2A8DIIKTA0UZ8S411K1QSNAY10G0ZXXBSSLUGBX63QPQIKYWTGYAXDF9WTUAN9JW3MBCN0UAGY0DQ4BZYEM86D0W3V7SI0C7C50PEMSJSEY6EER0O65DV8F8A9QVNH42VIHRZGH47XDL76A9CSFD2WCJ1WTIY2CFG5J9EZ1CO7RXGTA6489D259Y1EBU6I6UZDHFRW5FPK6CPD1T5O9RGI17HP17KCVC962IJL2NJA2TVC2PU2K69NP7Q529629U2NA4AUG1TM9AO0JN8ZT6OMZW3TX5W4AOJ74ITUNE9Y1I8E0A0FH09HKDVHA1V9HV4MVJ582LJS76NDYCNQRA5C94APCTT5RJE9JATIPN7IO2PEQP44X0OYJ1R2LHF5K2S40F7ROGDEXQ2ALDXDGACR4GLIWPESK70MJLIUPP7SQV1B2GN2PIZMAQ9XXDUUGF1LQLGX5X76HXL4IF5MGBB23MN2XR69VM76663C0PT69AGZ5RRHBADM1W3NYWPETBBTYWTZRX29VZVLU7BU59MHT96DMJVG5LV2IR3G9AJYQZCH7S8PG25Z98949DOSJYGPUX9VJL4HADMYP0GQUCWOQMZ8FAZXTWFI0UVYDPXHW5SEP3HQY4MS2240O2DN2HI6DKTFC3OM2L31Q0SMM3DUNN1TCAI4YJ57WNC7C82LX5WS2R6AZID70WKKDQAG9RBGZ8EYB6XZXIHHVZT3L1MRLQZHDXNU7TNTH03FLKMDATB6SWPOW36LAD5CS5OOFEP314CQY9ONELWXUCAREYVKVN5BK2N0RVVR6XWE7DBXJCLVSNOYZMVS5UE7BDVFORN31FWO4ZQW6YMXCNOXGBZLRGS7SB58HS0WF18PIIAPP58M995LE1P3H2WT3MBOZNFUZKZ870LUC3Y3J18JG6KYS71GI2UDWQ609MJAPOOCLGZMM5S5KTJTDENT9PC5RQYXGGG8K9W0C2NENX6V37RF4AXHW4FKJG3IBXOVFLOIU0TTA3C44LN2RISULJJ9ELSWG9ZXXT701NLGTJREAZBW2HYS39ZQSA5S5T9WG3HAJEMBAQ9UCJ3KYHLOB75BZWCNXYD8N875IKRXUUHG5A8XDC2R3540TQ6EYCZ93242DC9A2T8CE09SKO6G90PYUQL8W967GXWNWWWS1KEANYOXH8UM1KD8K7ZKC1V9RNWPVVBWO15FX3KGCMLAE68BONG34HOKCAZUK4FY04LD1NLZLJJP1HJ9SUI0QHYN99JQP503FRYSGB2Y0CYNDCBHVGOYZDNKN8HYNBWPDDHXPGN6X9CX261K0DGW4FPBO9LLCBRXPXMYI77V6JOUKTEHBWJ58TFQXKRCZ3KZ2ZORAL5M1M6TG87VZO1OYSIJ6GW1OQI1YWFZWMQUCK1C7AJANAKYOOIZIBG2XJSJG3ZTNZT1P3JK18FCRR3GPJHDWHC45PB2G4R8ZG8TSQ9E3E8E59KVD08LRX2QAOJQKFOOMIERGS8I56AQEB7GQP2T0XAXB6CXGBQ06DLXLSDJRTS</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-022569</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022481**<br>**Test case IDs:** TC-022481, TC-022519, TC-022553, TC-022587<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022481** (BR83_TS1_TC27) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022519 (BR83_TS2_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022553 (BR83_TS3_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022587 (BR83_TS4_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-022481** (BR83_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022481.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022481.json>))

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
      "AccountNumber": "582911506766014588392009",
      "CardDiscretionaryBlockData": "163221878732512074967441725117395486647447517661398",
      "EncryptedPINBlockData": "B38955AFDAC016D59622493CF49FC11AF4B1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224811",
      "ApprovalNumber": "ZE3C49",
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
          "VariableInformation": "0716"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-022481.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022481.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-022481, TC-022519, TC-022553, TC-022587</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-022571**<br>**Test case IDs:** TC-022571<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-022571** (BR83_TS4_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-022571** (BR83_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022571.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022571.json>))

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
      "AccountNumber": "184967124831365255427981",
      "CardDiscretionaryBlockData": "817892335429038511025361615275066733061704688782582",
      "EncryptedPINBlockData": "6E1695F54648D40F88D31896A2DA22D3FDAA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "225711",
      "ApprovalNumber": "L5JA2H",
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
      "TokenPANSuffix": "6766",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-022571.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022571.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-022571</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-022482**<br>**Test case IDs:** TC-022482..TC-022486<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-022482** (BR83_TS1_TC28) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022483 (BR83_TS1_TC29) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022484 (BR83_TS1_TC30) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022485 (BR83_TS1_TC31) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022486 (BR83_TS1_TC32) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-022482** (BR83_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-022482.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022482.json>))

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
      "AccountNumber": "996992378115633743496154",
      "CardDiscretionaryBlockData": "589892554039150102643809410740441217631475468855249",
      "EncryptedPINBlockData": "A12797633021117AAD6B79A5156D8CB4D70D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224821",
      "ApprovalNumber": "ZE3C49",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/acs_direct_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-022483</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-022482</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-022486</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-022484</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-022485</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-022588**<br>**Test case IDs:** TC-022466, TC-022468, TC-022474, TC-022482..TC-022486, TC-022504, TC-022506, TC-022512, TC-022538, TC-022540, TC-022546, TC-022572, TC-022574, TC-022580, TC-022588..TC-022592, TC-022594..TC-022614, TC-022616..TC-022627<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-022466 (BR83_TS1_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022468 (BR83_TS1_TC17) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022474 (BR83_TS1_TC23) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022482 (BR83_TS1_TC28) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022483 (BR83_TS1_TC29) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022484 (BR83_TS1_TC30) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022485 (BR83_TS1_TC31) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022486 (BR83_TS1_TC32) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-022504 (BR83_TS2_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022506 (BR83_TS2_TC14) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022512 (BR83_TS2_TC20) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022538 (BR83_TS3_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022540 (BR83_TS3_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022546 (BR83_TS3_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022572 (BR83_TS4_TC13) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022574 (BR83_TS4_TC15) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022580 (BR83_TS4_TC21) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-022588** (BR83_TS5_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022589 (BR83_TS5_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-022590 (BR83_TS5_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022591 (BR83_TS5_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022592 (BR83_TS5_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022594 (BR83_TS6_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022595 (BR83_TS6_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022596 (BR83_TS6_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022597 (BR83_TS6_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022598 (BR83_TS6_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022599 (BR83_TS6_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022600 (BR83_TS7_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022601 (BR83_TS7_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022602 (BR83_TS7_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022603 (BR83_TS7_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022604 (BR83_TS7_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022605 (BR83_TS7_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022606 (BR83_TS8_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022607 (BR83_TS8_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-022608 (BR83_TS8_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022609 (BR83_TS8_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022610 (BR83_TS8_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022611 (BR83_TS8_TC7) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022612 (BR83_TS9_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-022613 (BR83_TS9_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-022614 (BR83_TS9_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022616 (BR83_TS10_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-022617 (BR83_TS10_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-022618 (BR83_TS10_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022619 (BR83_TS10_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022620 (BR83_TS11_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-022621 (BR83_TS11_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-022622 (BR83_TS11_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022623 (BR83_TS11_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022624 (BR83_TS12_TC1) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-022625 (BR83_TS12_TC2) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-022626 (BR83_TS12_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022627 (BR83_TS12_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-022588** (BR83_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-022588.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022588.json>))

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
      "AccountNumber": "348574700214479693506630",
      "CardDiscretionaryBlockData": "894349036408896274451893256359169377353297018706907",
      "EncryptedPINBlockData": "15E1BB2C9A994C8C40E5CF17E098A6BF99CC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "225881",
      "ApprovalNumber": "PZWCZC",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-022588.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022588.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-022466 (step 2), TC-022468 (step 2), TC-022474 (step 2), TC-022482, TC-022483, TC-022484, TC-022485, TC-022486, TC-022504 (step 2), TC-022506 (step 2), TC-022512 (step 2), TC-022538 (step 2), TC-022540 (step 2), TC-022546 (step 2), TC-022572 (step 2), TC-022574 (step 2), TC-022580 (step 2), TC-022588, TC-022589, TC-022590, TC-022590 (step 2), TC-022591, TC-022591 (step 2), TC-022592, TC-022594, TC-022595, TC-022596, TC-022596 (step 2), TC-022597, TC-022597 (step 2), TC-022598, TC-022599, TC-022600, TC-022601, TC-022602, TC-022602 (step 2), TC-022603, TC-022603 (step 2), TC-022604, TC-022605, TC-022606, TC-022607, TC-022608, TC-022608 (step 2), TC-022609, TC-022609 (step 2), TC-022610, TC-022611, TC-022612, TC-022613, TC-022614, TC-022616, TC-022617, TC-022618, TC-022619, TC-022620, TC-022621, TC-022622, TC-022623, TC-022624, TC-022625, TC-022626, TC-022627</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022453**<br>**Test case IDs:** TC-022453, TC-022494, TC-022527, TC-022561<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022453** (BR83_TS1_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022494 (BR83_TS2_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022527 (BR83_TS3_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022561 (BR83_TS4_TC6) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-022453** (BR83_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022453.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022453.json>))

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
      "AccountNumber": "582911506766014588392009",
      "CardDiscretionaryBlockData": "163221878732512074967441725117395486647447517661398",
      "EncryptedPINBlockData": "B38955AFDAC016D59622493CF49FC11AF4B1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224531",
      "ApprovalNumber": "ZE3C49",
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
          "VariableInformation": "04527159"  // ❌ ACTUAL "04527159" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `04527159` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '04527159' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-022453.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022453.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>04527159</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022453</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>17735763</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022494</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>85170747</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022527</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>85529107</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022561</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-022479**<br>**Test case IDs:** TC-022479, TC-022517, TC-022551, TC-022585<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022479** (BR83_TS1_TC26) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022517 (BR83_TS2_TC24) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022551 (BR83_TS3_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022585 (BR83_TS4_TC25) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-022479** (BR83_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022479.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022479.json>))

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
      "AccountNumber": "582911506766014588392009",
      "CardDiscretionaryBlockData": "163221878732512074967441725117395486647447517661398",
      "EncryptedPINBlockData": "B38955AFDAC016D59622493CF49FC11AF4B1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "224791",
      "ApprovalNumber": "ZE3C49",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-022479.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022479.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-022479, TC-022517, TC-022551, TC-022585</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-022571**<br>**Test case IDs:** TC-022571<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-022571** (BR83_TS4_TC12) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-022571** (BR83_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022571.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022571.json>))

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
      "AccountNumber": "184967124831365255427981",
      "CardDiscretionaryBlockData": "817892335429038511025361615275066733061704688782582",
      "EncryptedPINBlockData": "6E1695F54648D40F88D31896A2DA22D3FDAA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "225711",
      "ApprovalNumber": "L5JA2H",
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
      "TokenPANSuffix": "6766",  // ❌ ACTUAL "6766" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `6766` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-022571.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022571.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>6766</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-022571</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-022590**<br>**Test case IDs:** TC-022590..TC-022591, TC-022596..TC-022597, TC-022602..TC-022603, TC-022608..TC-022609<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-022590** (BR83_TS5_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022591 (BR83_TS5_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022596 (BR83_TS6_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022597 (BR83_TS6_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022602 (BR83_TS7_TC3) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022603 (BR83_TS7_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022608 (BR83_TS8_TC4) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022609 (BR83_TS8_TC5) - BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-022590** (BR83_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-022590.step1.return.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022590.step1.return.json>))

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
      "AccountNumber": "435086525641872119079252",
      "CardDiscretionaryBlockData": "378653322962188110185524343574220728452731910214047",
      "EncryptedPINBlockData": "43AFA0A705F18D2C69871FBF6A949988A899",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "225901",
      "ApprovalNumber": "KS1KP3",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-022590.step2.void-return.json](<../../../Full-run-11_Dec/acs_direct_ebt/test_data/TD-TC-022590.step2.void-return.json>))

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
      "AccountNumber": "435086525641872119079252",
      "CardDiscretionaryBlockData": "378653322962188110185524343574220728452731910214047",
      "EncryptedPINBlockData": "A043BAF64752C340CB7F7E69D1F971552290",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "225901",
      "ApprovalNumber": "UKLNI2",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/acs_direct_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-022590 (step 2), TC-022591 (step 2), TC-022596 (step 2), TC-022597 (step 2), TC-022602 (step 2), TC-022603 (step 2), TC-022608 (step 2), TC-022609 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011330Z` · 2026-12-13 01:13 UTC
