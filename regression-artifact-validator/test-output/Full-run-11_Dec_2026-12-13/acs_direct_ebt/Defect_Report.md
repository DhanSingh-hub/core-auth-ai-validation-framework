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

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T232714Z` · 2026-12-12 23:33 UTC
