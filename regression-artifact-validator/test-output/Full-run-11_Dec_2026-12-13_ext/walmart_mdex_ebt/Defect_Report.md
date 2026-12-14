# Full-run-11_Dec - walmart_mdex_ebt (BR57 BUYPASS ATL105 Walmart MDEX EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/walmart_mdex_ebt](<../../../Full-run-11_Dec/walmart_mdex_ebt>) - BR `walmart_mdex_ebt` (BR57 BUYPASS ATL105 Walmart MDEX EBT, build `full-atl105-d194018106`), validated only from this run's own files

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
<tr><td>11</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-016599**<br>**Test case IDs:** TC-016599..TC-016600, TC-016602..TC-016604, TC-016606..TC-016607, TC-016611..TC-016615, TC-016617..TC-016629, TC-016632, TC-016634..TC-016641, TC-016643..TC-016645, TC-016647..TC-016648, TC-016652..TC-016655, TC-016657..TC-016667, TC-016669..TC-016670, TC-016672..TC-016674, TC-016676..TC-016678, TC-016680..TC-016681, TC-016685..TC-016688, TC-016690..TC-016701, TC-016703..TC-016704, TC-016706..TC-016708, TC-016710..TC-016712, TC-016714..TC-016715, TC-016719..TC-016722, TC-016724..TC-016735, TC-016737..TC-016738, TC-016740..TC-016745, TC-016747..TC-016767, TC-016769..TC-016780<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-016599** (BR57_TS1_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016600 (BR57_TS1_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016602 (BR57_TS1_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016603 (BR57_TS1_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016604 (BR57_TS1_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016606 (BR57_TS1_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016607 (BR57_TS1_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016611 (BR57_TS1_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016612 (BR57_TS1_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016613 (BR57_TS1_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016614 (BR57_TS1_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016615 (BR57_TS1_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016617 (BR57_TS1_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016618 (BR57_TS1_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016619 (BR57_TS1_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016620 (BR57_TS1_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016621 (BR57_TS1_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016622 (BR57_TS1_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016623 (BR57_TS1_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016624 (BR57_TS1_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016625 (BR57_TS1_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016626 (BR57_TS1_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016627 (BR57_TS1_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016628 (BR57_TS1_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016629 (BR57_TS1_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016632 (BR57_TS1_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016634 (BR57_TS1_TC27) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016635 (BR57_TS1_TC28) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016636 (BR57_TS1_TC29) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016637 (BR57_TS1_TC30) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016638 (BR57_TS1_TC31) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016639 (BR57_TS1_TC32) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016640 (BR57_TS2_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016641 (BR57_TS2_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016643 (BR57_TS2_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016644 (BR57_TS2_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016645 (BR57_TS2_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016647 (BR57_TS2_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016648 (BR57_TS2_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016652 (BR57_TS2_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016653 (BR57_TS2_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016654 (BR57_TS2_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016655 (BR57_TS2_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016657 (BR57_TS2_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016658 (BR57_TS2_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016659 (BR57_TS2_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016660 (BR57_TS2_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016661 (BR57_TS2_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016662 (BR57_TS2_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016663 (BR57_TS2_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016664 (BR57_TS2_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016665 (BR57_TS2_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016666 (BR57_TS2_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016667 (BR57_TS2_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016669 (BR57_TS2_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016670 (BR57_TS2_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016672 (BR57_TS2_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016673 (BR57_TS3_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016674 (BR57_TS3_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016676 (BR57_TS3_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016677 (BR57_TS3_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016678 (BR57_TS3_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016680 (BR57_TS3_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016681 (BR57_TS3_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016685 (BR57_TS3_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016686 (BR57_TS3_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016687 (BR57_TS3_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016688 (BR57_TS3_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016690 (BR57_TS3_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-016691 (BR57_TS3_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016692 (BR57_TS3_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016693 (BR57_TS3_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016694 (BR57_TS3_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016695 (BR57_TS3_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016696 (BR57_TS3_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016697 (BR57_TS3_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016698 (BR57_TS3_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016699 (BR57_TS3_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016700 (BR57_TS3_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016701 (BR57_TS3_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016703 (BR57_TS3_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016704 (BR57_TS3_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016706 (BR57_TS3_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016707 (BR57_TS4_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016708 (BR57_TS4_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016710 (BR57_TS4_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016711 (BR57_TS4_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016712 (BR57_TS4_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016714 (BR57_TS4_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016715 (BR57_TS4_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016719 (BR57_TS4_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016720 (BR57_TS4_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016721 (BR57_TS4_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016722 (BR57_TS4_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016724 (BR57_TS4_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-016725 (BR57_TS4_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016726 (BR57_TS4_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016727 (BR57_TS4_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016728 (BR57_TS4_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016729 (BR57_TS4_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016730 (BR57_TS4_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016731 (BR57_TS4_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016732 (BR57_TS4_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016733 (BR57_TS4_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016734 (BR57_TS4_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016735 (BR57_TS4_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016737 (BR57_TS4_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016738 (BR57_TS4_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016740 (BR57_TS4_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016741 (BR57_TS5_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016742 (BR57_TS5_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-016743 (BR57_TS5_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016744 (BR57_TS5_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016745 (BR57_TS5_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016747 (BR57_TS6_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016748 (BR57_TS6_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016749 (BR57_TS6_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016750 (BR57_TS6_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016751 (BR57_TS6_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016752 (BR57_TS6_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016753 (BR57_TS7_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016754 (BR57_TS7_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016755 (BR57_TS7_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016756 (BR57_TS7_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016757 (BR57_TS7_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016758 (BR57_TS7_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016759 (BR57_TS8_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016760 (BR57_TS8_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016761 (BR57_TS8_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016762 (BR57_TS8_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016763 (BR57_TS8_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016764 (BR57_TS8_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016765 (BR57_TS9_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016766 (BR57_TS9_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-016767 (BR57_TS9_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016769 (BR57_TS10_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016770 (BR57_TS10_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016771 (BR57_TS10_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016772 (BR57_TS10_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016773 (BR57_TS11_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-016774 (BR57_TS11_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016775 (BR57_TS11_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016776 (BR57_TS11_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016777 (BR57_TS12_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016778 (BR57_TS12_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016779 (BR57_TS12_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016780 (BR57_TS12_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-016599** (BR57_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016599.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016599.json>))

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
      "AccountNumber": "240819862179702563530785",
      "CardDiscretionaryBlockData": "105367020645900815369341671015130437803976812665566",
      "EncryptedPINBlockData": "5A0108286B696010EB1FBD8F2D6954AD8CE9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "165991",
      "ApprovalNumber": "6CO1TD",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-016599.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016599.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-016695 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-016773, TC-016774, TC-016775, TC-016776</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-016693 (step 2), TC-016694 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-016673, TC-016674, TC-016676, TC-016677, TC-016678, TC-016680, TC-016681, TC-016685, TC-016686, TC-016687, TC-016688, TC-016690, TC-016691, TC-016691 (step 2), TC-016692, TC-016692 (step 2), TC-016693, TC-016694, TC-016695, TC-016696, TC-016696 (step 2), TC-016696 (step 3), TC-016697, TC-016697 (step 2), TC-016698, TC-016698 (step 2), TC-016698 (step 3), TC-016698 (step 4), TC-016699, TC-016699 (step 2), TC-016700, TC-016700 (step 2), TC-016701, TC-016703, TC-016704, TC-016706, TC-016753, TC-016754, TC-016755, TC-016755 (step 2), TC-016756, TC-016756 (step 2), TC-016757, TC-016758</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-016623 (step 2), TC-016661 (step 2), TC-016729 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-016765, TC-016766, TC-016767, TC-016769, TC-016770, TC-016771, TC-016772, TC-016777, TC-016778, TC-016779, TC-016780</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-016621 (step 2), TC-016622 (step 2), TC-016659 (step 2), TC-016660 (step 2), TC-016727 (step 2), TC-016728 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-016599, TC-016600, TC-016602, TC-016603, TC-016604, TC-016606, TC-016607, TC-016611, TC-016612, TC-016613, TC-016614, TC-016615, TC-016617, TC-016618, TC-016619, TC-016619 (step 2), TC-016620, TC-016620 (step 2), TC-016621, TC-016622, TC-016623, TC-016624, TC-016624 (step 2), TC-016624 (step 3), TC-016625, TC-016625 (step 2), TC-016626, TC-016626 (step 2), TC-016626 (step 3), TC-016626 (step 4), TC-016627, TC-016627 (step 2), TC-016628, TC-016628 (step 2), TC-016629, TC-016632, TC-016634, TC-016635, TC-016636, TC-016637, TC-016638, TC-016639, TC-016640, TC-016641, TC-016643, TC-016644, TC-016645, TC-016647, TC-016648, TC-016652, TC-016653, TC-016654, TC-016655, TC-016657, TC-016657 (step 2), TC-016658, TC-016658 (step 2), TC-016659, TC-016660, TC-016661, TC-016662, TC-016662 (step 2), TC-016662 (step 3), TC-016663, TC-016663 (step 2), TC-016664, TC-016664 (step 2), TC-016664 (step 3), TC-016664 (step 4), TC-016665, TC-016665 (step 2), TC-016666, TC-016666 (step 2), TC-016667, TC-016669, TC-016670, TC-016672, TC-016707, TC-016708, TC-016710, TC-016711, TC-016712, TC-016714, TC-016715, TC-016719, TC-016720, TC-016721, TC-016722, TC-016724, TC-016725, TC-016725 (step 2), TC-016726, TC-016726 (step 2), TC-016727, TC-016728, TC-016729, TC-016730, TC-016730 (step 2), TC-016730 (step 3), TC-016731, TC-016731 (step 2), TC-016732, TC-016732 (step 2), TC-016732 (step 3), TC-016732 (step 4), TC-016733, TC-016733 (step 2), TC-016734, TC-016734 (step 2), TC-016735, TC-016737, TC-016738, TC-016740, TC-016741, TC-016742, TC-016743, TC-016743 (step 2), TC-016744, TC-016744 (step 2), TC-016745, TC-016747, TC-016748, TC-016749, TC-016749 (step 2), TC-016750, TC-016750 (step 2), TC-016751, TC-016752, TC-016759, TC-016760, TC-016761, TC-016761 (step 2), TC-016762, TC-016762 (step 2), TC-016763, TC-016764</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-016599**<br>**Test case IDs:** TC-016599..TC-016600, TC-016602..TC-016604, TC-016606..TC-016607, TC-016611..TC-016615, TC-016617..TC-016629, TC-016632, TC-016634..TC-016635, TC-016640..TC-016641, TC-016643..TC-016645, TC-016647..TC-016648, TC-016652..TC-016655, TC-016657..TC-016667, TC-016669..TC-016670, TC-016672..TC-016674, TC-016676..TC-016678, TC-016680..TC-016681, TC-016685..TC-016688, TC-016690..TC-016701, TC-016703..TC-016704, TC-016706..TC-016708, TC-016710..TC-016712, TC-016714..TC-016715, TC-016719..TC-016722, TC-016724..TC-016735, TC-016737..TC-016738, TC-016740<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-016599** (BR57_TS1_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016600 (BR57_TS1_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016602 (BR57_TS1_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016603 (BR57_TS1_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016604 (BR57_TS1_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016606 (BR57_TS1_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016607 (BR57_TS1_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016611 (BR57_TS1_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016612 (BR57_TS1_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016613 (BR57_TS1_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016614 (BR57_TS1_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016615 (BR57_TS1_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016617 (BR57_TS1_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016618 (BR57_TS1_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016619 (BR57_TS1_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016620 (BR57_TS1_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016621 (BR57_TS1_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016622 (BR57_TS1_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016623 (BR57_TS1_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016624 (BR57_TS1_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016625 (BR57_TS1_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016626 (BR57_TS1_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016627 (BR57_TS1_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016628 (BR57_TS1_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016629 (BR57_TS1_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016632 (BR57_TS1_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016634 (BR57_TS1_TC27) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016635 (BR57_TS1_TC28) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016640 (BR57_TS2_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016641 (BR57_TS2_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016643 (BR57_TS2_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016644 (BR57_TS2_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016645 (BR57_TS2_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016647 (BR57_TS2_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016648 (BR57_TS2_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016652 (BR57_TS2_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016653 (BR57_TS2_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016654 (BR57_TS2_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016655 (BR57_TS2_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016657 (BR57_TS2_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016658 (BR57_TS2_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016659 (BR57_TS2_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016660 (BR57_TS2_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016661 (BR57_TS2_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016662 (BR57_TS2_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016663 (BR57_TS2_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016664 (BR57_TS2_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016665 (BR57_TS2_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016666 (BR57_TS2_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016667 (BR57_TS2_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016669 (BR57_TS2_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016670 (BR57_TS2_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016672 (BR57_TS2_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016673 (BR57_TS3_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016674 (BR57_TS3_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016676 (BR57_TS3_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016677 (BR57_TS3_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016678 (BR57_TS3_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016680 (BR57_TS3_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016681 (BR57_TS3_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016685 (BR57_TS3_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016686 (BR57_TS3_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016687 (BR57_TS3_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016688 (BR57_TS3_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016690 (BR57_TS3_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-016691 (BR57_TS3_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016692 (BR57_TS3_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016693 (BR57_TS3_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016694 (BR57_TS3_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016695 (BR57_TS3_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016696 (BR57_TS3_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016697 (BR57_TS3_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016698 (BR57_TS3_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016699 (BR57_TS3_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016700 (BR57_TS3_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016701 (BR57_TS3_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016703 (BR57_TS3_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016704 (BR57_TS3_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016706 (BR57_TS3_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016707 (BR57_TS4_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016708 (BR57_TS4_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016710 (BR57_TS4_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016711 (BR57_TS4_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016712 (BR57_TS4_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016714 (BR57_TS4_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016715 (BR57_TS4_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016719 (BR57_TS4_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016720 (BR57_TS4_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016721 (BR57_TS4_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016722 (BR57_TS4_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016724 (BR57_TS4_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-016725 (BR57_TS4_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016726 (BR57_TS4_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016727 (BR57_TS4_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016728 (BR57_TS4_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016729 (BR57_TS4_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016730 (BR57_TS4_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016731 (BR57_TS4_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016732 (BR57_TS4_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016733 (BR57_TS4_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016734 (BR57_TS4_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016735 (BR57_TS4_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016737 (BR57_TS4_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016738 (BR57_TS4_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016740 (BR57_TS4_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016599** (BR57_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016599.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016599.json>))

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
      "AccountNumber": "240819862179702563530785",
      "CardDiscretionaryBlockData": "105367020645900815369341671015130437803976812665566",
      "EncryptedPINBlockData": "5A0108286B696010EB1FBD8F2D6954AD8CE9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "165991",
      "ApprovalNumber": "6CO1TD",  // ❌ ACTUAL "6CO1TD" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `6CO1TD` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-016599.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016599.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1DWJZ2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016733</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>34W2XN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016661</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3TCQNF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016657</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3XE275</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016659</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>47YZ1O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016619</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4N3DUM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016696 (step 3)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>505S76</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016626</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5EF98P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016662 (step 3)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5NE9XL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016662</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6CO1TD</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-016599, TC-016600, TC-016602, TC-016603, TC-016604, TC-016606, TC-016607, TC-016611, TC-016612, TC-016613, TC-016614, TC-016615, TC-016617, TC-016618, TC-016632, TC-016634, TC-016635</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6ODMJ0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016622</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7N5I4Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016727</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7QY5VJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016725</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>94BLHB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016658</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9I8CET</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016701</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9QE4KY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016664</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AXVWF5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016734</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B35BJ9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016621</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BCYL85</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016730 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CPRBY5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016620</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CWQKCB</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-016640, TC-016641, TC-016643, TC-016644, TC-016645, TC-016647, TC-016648, TC-016652, TC-016653, TC-016654, TC-016655, TC-016669, TC-016670, TC-016672</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DAT0S8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016728</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DYXPBU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016699</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EPKQII</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016660</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FLZAL0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016667</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FV524D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016629</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FYATQM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016729</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G4DV0M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016691</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GANWE8</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-016707, TC-016708, TC-016710, TC-016711, TC-016712, TC-016714, TC-016715, TC-016719, TC-016720, TC-016721, TC-016722, TC-016724, TC-016737, TC-016738, TC-016740</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HMDPCQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016663</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I856VN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016698</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JL2ZOB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016628</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JRH2D9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016731</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JRS0YY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016624 (step 3)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KIP8L7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016700</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M9HC83</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016694</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OVYKBK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016697</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QV2USR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016696</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SQDZR4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016726</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TGW2GK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016735</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TM3IWH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016730</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TMDXW9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016627</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TNYVW4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016693</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>USTGQ5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016732</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>USZ5CR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016625</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V3QMZX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016695</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VA3SCW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016666</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W5W2OW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016623</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W8W4VT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016692</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XEDIA4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016624</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XKI5J8</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-016673, TC-016674, TC-016676, TC-016677, TC-016678, TC-016680, TC-016681, TC-016685, TC-016686, TC-016687, TC-016688, TC-016690, TC-016703, TC-016704, TC-016706</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZSE1KZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016665</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-016599**<br>**Test case IDs:** TC-016599..TC-016600, TC-016602..TC-016604, TC-016606..TC-016607, TC-016611..TC-016615, TC-016617..TC-016629, TC-016632, TC-016634..TC-016641, TC-016643..TC-016645, TC-016647..TC-016648, TC-016652..TC-016655, TC-016657..TC-016667, TC-016669..TC-016670, TC-016672, TC-016741..TC-016745, TC-016747..TC-016752, TC-016765..TC-016767, TC-016769..TC-016772<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-016599** (BR57_TS1_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016600 (BR57_TS1_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016602 (BR57_TS1_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016603 (BR57_TS1_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016604 (BR57_TS1_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016606 (BR57_TS1_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016607 (BR57_TS1_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016611 (BR57_TS1_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016612 (BR57_TS1_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016613 (BR57_TS1_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016614 (BR57_TS1_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016615 (BR57_TS1_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016617 (BR57_TS1_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016618 (BR57_TS1_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016619 (BR57_TS1_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016620 (BR57_TS1_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016621 (BR57_TS1_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016622 (BR57_TS1_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016623 (BR57_TS1_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016624 (BR57_TS1_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016625 (BR57_TS1_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016626 (BR57_TS1_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016627 (BR57_TS1_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016628 (BR57_TS1_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016629 (BR57_TS1_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016632 (BR57_TS1_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016634 (BR57_TS1_TC27) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016635 (BR57_TS1_TC28) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016636 (BR57_TS1_TC29) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016637 (BR57_TS1_TC30) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016638 (BR57_TS1_TC31) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016639 (BR57_TS1_TC32) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016640 (BR57_TS2_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016641 (BR57_TS2_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016643 (BR57_TS2_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016644 (BR57_TS2_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016645 (BR57_TS2_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016647 (BR57_TS2_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016648 (BR57_TS2_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016652 (BR57_TS2_TC8) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016653 (BR57_TS2_TC9) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016654 (BR57_TS2_TC10) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016655 (BR57_TS2_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016657 (BR57_TS2_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016658 (BR57_TS2_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016659 (BR57_TS2_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016660 (BR57_TS2_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016661 (BR57_TS2_TC16) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016662 (BR57_TS2_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016663 (BR57_TS2_TC18) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016664 (BR57_TS2_TC19) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016665 (BR57_TS2_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016666 (BR57_TS2_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016667 (BR57_TS2_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016669 (BR57_TS2_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016670 (BR57_TS2_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016672 (BR57_TS2_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016741 (BR57_TS5_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016742 (BR57_TS5_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-016743 (BR57_TS5_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016744 (BR57_TS5_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016745 (BR57_TS5_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016747 (BR57_TS6_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016748 (BR57_TS6_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016749 (BR57_TS6_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016750 (BR57_TS6_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016751 (BR57_TS6_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016752 (BR57_TS6_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016765 (BR57_TS9_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016766 (BR57_TS9_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-016767 (BR57_TS9_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016769 (BR57_TS10_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016770 (BR57_TS10_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016771 (BR57_TS10_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016772 (BR57_TS10_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-016599** (BR57_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016599.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016599.json>))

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
      "AccountNumber": "240819862179702563530785",
      "CardDiscretionaryBlockData": "105367020645900815369341671015130437803976812665566",  // ❌ ACTUAL "105367020645900815369341671015130437803976812665566" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "5A0108286B696010EB1FBD8F2D6954AD8CE9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "165991",
      "ApprovalNumber": "6CO1TD",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `105367020645900815369341671015130437803976812665566` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-016599.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016599.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>013912635933119494912272171131641181781833734962031</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016771</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>034758506969402780359137513053879866943835671380127</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016667</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>037586487853383739175583350198600733429482646655740</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016743, TC-016743 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>042379674104258115638497270681890266652697641328460</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016623 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>076186628967799528381583270929101633942131361116967</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016767</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>105367020645900815369341671015130437803976812665566</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-016599, TC-016602, TC-016603, TC-016604, TC-016606, TC-016607, TC-016611, TC-016612, TC-016613, TC-016614, TC-016617, TC-016618, TC-016632, TC-016634</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>133765135623944955528010338508337411036228898888493</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016662, TC-016662 (step 2), TC-016662 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>136832101458992876653589283587734857021745451698882</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016659, TC-016659 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>161306982325286672590968559769630293284701512617573</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016661</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>175250120285240582167601273288513944607633903459949</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016629</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>176399038809013863079460552853279571201626078652261</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016661 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>189881777184096966132843033150506253276670507754927</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-016626, TC-016626 (step 2), TC-016626 (step 3), TC-016626 (step 4)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>199685373481159758862312144456797783005813469322530</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016745</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>225975718179484155523843155689335279862513852809339</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016748</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>257132525176593509824294604679728098790313384910745</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016657, TC-016657 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>259565575118606719045029349505377196611594715030637</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016747, TC-016752</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>287039020925125752583237347053601282848879537932363</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016660, TC-016660 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>293443550309924133253784477949912205269426769401758</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016621, TC-016621 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>298142140187104289671723527222109475035232977303957</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016622, TC-016622 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>308802718285767705901302120813149421672367471342446</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016637</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>335573509285667035923669093716343287870994545612828</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016600</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>365536009295119402004226220918384740935738348780780</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016663, TC-016663 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>376310089895347760778013207393141130385071002792818</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016625, TC-016625 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>396878409621493602212965750065006265387316909914024</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016750, TC-016750 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>408993020109857954425206096857600059062125208746357</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016635</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>440411321427255601286265555938722251324848218873765</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016741</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>463717728038988925241712306530938488251038301019823</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016666, TC-016666 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>470500575847670415527191478315464327895168874555308</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016749, TC-016749 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>514925858055354413680472895505262826411930758432892</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016615</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>534382650650227945963108343994888617795383560091279</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016769, TC-016772</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>537748429941171558723751367485645452755292799581436</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016751</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>552848911955649933821120966920085536006549271805006</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016639</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>573864974481515249235700287895077693507747953672387</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-016664, TC-016664 (step 2), TC-016664 (step 3), TC-016664 (step 4)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>585085631358341891479108288206803489680401524718489</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016620, TC-016620 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>669145162716523491973351303316228763201213746727925</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016619, TC-016619 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>687879544352226200466816756886292160491354725577298</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016638</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>725396172000919878662660153178031487579130208993040</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016742</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>731116195260256349132266683512290569673488472197578</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-016640, TC-016643, TC-016644, TC-016645, TC-016647, TC-016648, TC-016652, TC-016653, TC-016654, TC-016669, TC-016670, TC-016672</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807071752495751492655413260307003955836271917126367</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016658, TC-016658 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>817763990409392371950455179170312137170807224283014</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016655</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>820290794060580306996723523944677301007270187267639</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016770</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>830183721062364671596490352226710447896245535450497</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016628, TC-016628 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>835471662288332886242990038120452924987209712521726</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016623</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>839100178851647781673790848745017025791972738344570</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016665, TC-016665 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>912202917011153203943150579619458339452002130590752</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016627, TC-016627 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>913994541154781347916092320023149353023668903191990</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016624, TC-016624 (step 2), TC-016624 (step 3)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>917732470267169451880286061612336314551998723488751</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016636</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>920767976860000028845128680444506255118134189489774</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016766</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>930569482503982593230010516515357224653866691000341</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016744, TC-016744 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>940937640958047980400147398295668430344090777304911</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016765</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>994394188858560853570334105487576839529068847356523</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016641</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-016627**<br>**Test case IDs:** TC-016627..TC-016629, TC-016665..TC-016667, TC-016699..TC-016701, TC-016733..TC-016735, TC-016744..TC-016745, TC-016750..TC-016751, TC-016756..TC-016757, TC-016762..TC-016763, TC-016767, TC-016771, TC-016775, TC-016779<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-016627** (BR57_TS1_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016628 (BR57_TS1_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016629 (BR57_TS1_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016665 (BR57_TS2_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016666 (BR57_TS2_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016667 (BR57_TS2_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016699 (BR57_TS3_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016700 (BR57_TS3_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016701 (BR57_TS3_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016733 (BR57_TS4_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016734 (BR57_TS4_TC22) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016735 (BR57_TS4_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016744 (BR57_TS5_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016745 (BR57_TS5_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016750 (BR57_TS6_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016751 (BR57_TS6_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016756 (BR57_TS7_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016757 (BR57_TS7_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016762 (BR57_TS8_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016763 (BR57_TS8_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016767 (BR57_TS9_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016771 (BR57_TS10_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016775 (BR57_TS11_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016779 (BR57_TS12_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-016627** (BR57_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016627.step1.purchase.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016627.step1.purchase.json>))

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
      "AccountNumber": "715191637437211735419104",
      "CardDiscretionaryBlockData": "912202917011153203943150579619458339452002130590752",
      "EncryptedPINBlockData": "EDCE13AFADC00985776E049A46B56375B9DC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166271",
      "ApprovalNumber": "TMDXW9",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-016627.step2.reversal.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016627.step2.reversal.json>))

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
      "AccountNumber": "715191637437211735419104",
      "CardDiscretionaryBlockData": "912202917011153203943150579619458339452002130590752",
      "EncryptedPINBlockData": "796FC55B95AD38DACAA877F91E614B2EE1B9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166271",
      "ApprovalNumber": "LU0CB2",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-016627.step3.totals.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016627.step3.totals.json>))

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
      "HardwareVersion": "A3WIG717",
      "SoftwareVersion": "XQ58BBX8",
      "FirmwareVersion": "1VG0D828",
      "SequenceNumber": "166272",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-016627.step3.totals.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016627.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-016627 (step 3), TC-016628 (step 3), TC-016629 (step 2), TC-016665 (step 3), TC-016666 (step 3), TC-016667 (step 2), TC-016699 (step 3), TC-016700 (step 3), TC-016701 (step 2), TC-016733 (step 3), TC-016734 (step 3), TC-016735 (step 2), TC-016744 (step 3), TC-016745 (step 2), TC-016750 (step 3), TC-016751 (step 2), TC-016756 (step 3), TC-016757 (step 2), TC-016762 (step 3), TC-016763 (step 2), TC-016767 (step 2), TC-016771 (step 2), TC-016775 (step 2), TC-016779 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016615**<br>**Test case IDs:** TC-016615, TC-016655, TC-016688, TC-016722<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016615** (BR57_TS1_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016655 (BR57_TS2_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016688 (BR57_TS3_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016722 (BR57_TS4_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-016615** (BR57_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016615.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016615.json>))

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
      "AccountNumber": "093435814428347434980869",
      "CardDiscretionaryBlockData": "514925858055354413680472895505262826411930758432892",
      "EncryptedPINBlockData": "62BF43700BE8FDD8275D96416E86C8F002E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166151",
      "ApprovalNumber": "6CO1TD",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "1349688035",
      "WICDiscountAmount": "0000000000000000000000000000000048327661",  // ❌ ACTUAL "0000000000000000000000000000000048327661" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "L36AGIPAWYVKJ39BFOSVYKGA179R5Y4D3E55W8DYKM75XVT7JGBT5EPVGA8YDD15BTX2MEZ4OYIPD54DYDV1WPMBKK6GMY74YUO0LUBVW8UJ5G13WBBMP3MZD0JSSCFNAQG6DQ50ASJZYUR9K043R5Z7ME04Q49BECF3DQXERY1GGB2EO7DJU5VT16XA0OKWHD8ENTCBCUPOTYREJGDEVD1CCV112VY5CMBS2ER5TUQ0XITL6IPOJF3LMTDAVOR7TFXOU87N5CMPBUWE9BDJ6ACYFR7BTRGFSZ4GYVOEVT15GGI02BXB039S79QCPQ867IB5JW8T5VM9AM3DW7Z343M83ESPV4LQJQKXDPPPF6VLNCMFWFXYX7SYJ48W10ZC56TY5QQ90W59TUG4UTOYOTB39H0B24KITDQ5WI1SGTO52AFT3L7WRP73RQ669I4QD69DJLOFTL3OH7PD4LNVMVXHQWMJQD0DG8KY1LZQP6DYPXXES3JTPLUUAKJGQO6514X7GX9JAC9PFZT4QXA0NX9A6CN8HUDPG75YV94RPE6HLBEV33YNOODV449GL8S7ASA7D8EK0Z1CF5GJC7NISI7BCQ719CBY53RQO8EKWY63F8REUPHW2CPTPYHRYB0DIA9D6FISOS0TJ5645NUVQTIRTS59WRL9V0X3T91XDEC91OOI1IBVHKO3LXEUT6CWVWNR0DHSPK14R1DQA423OJ74SGGCUE2CCZODI5GQHZ18G6MFA5T9X05UC2BNYWN44LNCM65RN6CWW4OX83SAF2RZ3AZFMV2IKA9DALVGSM2L1FO8T261F0E41HZBINZT51Z1S3B5V6B4TK73EXVRU0O8ZHJP1EM2WIP0TQPDACM6XBBKI0BMOUY9Q3HXGJ01Z54OLBTYWXHD0U07IACQ8ZMZ9OAA4ZMH26B5SHTJSDU1XSDC533FFCA4OQUGV8YZ7E4WY0ZCGAJPI5KVQ7W4A29MFKKX4F1GOOEAC84JCI3082OFLQVAMHVW2NWAD2ABSLI23CXQSEE73IH8HK5XB3UIRIWQOVHP5MXNEQXO5M2940GIACL6O7M6LSD63H5NBSUV69QT88AK93MYK61R70LPZGEAAIDGTPY0CRN7Z8GREGQ118XEMLIMFAUEQKE2X63SMDPNSASPVM7AY8KW6C80GGWOXF7B3FNH6B3NEOX19GLLUHNFWH1L9WLZKGEHH24E3RQSCTA91BEQZ8R7GC1GVXTFQCQKMZ4AFQHXXGDKSJMVPMGDGV8DK9AP1EWG4PVO9H4JA321FMOPWZZ9VI4CLI0QY4JD142R426T9B89TZRHW5BLVACJ3BT1M51R9DT1MH4838QRNNYPOGN6OJOIH96PZS5YNZ5A0BJUPPEZ6F1DZKMXEX5XGGRNQ1189B598GEGUOCUROUMT1PRT9B410X7F794QG9JUUM9JYFQQGASJO44WLS1AZTKIWY21HFN0HULDCBPEWX44R9H8F1JMDEQEAWDI568FE0X1DA78SMBJUYYJ0GXIGI73OMBSSVX0S4TTIV1KRHVH3W69B9HGI9XLW8HAXBHHEF0ZT2MLKCK10COOQWDWY8HG0DTU3NS3Y1C2RD627PK74A8F3H7XMXJCW108DZ3GMEWIN97B31GCOT9RX669DUWWMHP1EQUZ1JLQFV29NQFTQ8LC0NYWPLV28SW57UOAD5PU5HGQZUQSOHLV3KUFSKIGYUOO58CL0SLZAXHDMBHPYR0594141XA97Y324N41VVSSRJQRDI28OCT7GXHFUF4HIRIK1BVDHTYDLRJXZE410Z8S9IKA515OYA7GUL0JCJ2R8WNDIC2WI7BZ909AFKTNPYACECFFK5HEQ4W0VQZBWSDKM2V1SN3FQXU65XVA5VB6RET4T181OXXTI6J1AHU8H9HR1OO8MEAMRE2OJ8YXTRRXBSCABUFM8UIK974FFSM42UQN3HY98NL0HYZVMKNPYL3K3LPI331XO9L679EJ9NYJHG2EDJU07OYNMNEE8QUNAPNGM2OARQ7QCOALWE87JY9D02XQ87J9WLNLVYF4OQ07FYU99N0AI6W08WD5TD070N37Q8KMW86I9YUWU5E0GFABTQBW219AYLXXCJSA1LHPCU3NGRJ6TOMTKDVNL4TX9J1P4240XB8TG6E4GKYGBBO2E6R2R6T1YP1FAIM19JBKCMZL6EZIUKYL1TPUTUCVODYLFB3JEZHOEVF7BT7F52C7NQW6DWSFA70J6LU19IUB9VVM9OF9D5BQ8HP549OFRLYYKQTWBXLUXXYFFTXXYOAV7ZKP4DVH57BFHFGW0D77GSA3REMIFDRUA3KM7UIDXS841DXAZS60POITBX3NA2R0A2RDLGQABL5MPECMEIXBA4MPC9QYZUUILA7NB869RQOOWARLILNL5K9DDOKEPBPVSIK9ZM4FFII8N0ZSRX00US0RMBYD0S2RTDODIAMWH1S9ZMY7R2S3ZFC1BCGA3FO0RC8DJPJ6HMN2LD1U3AMKZHHAV48GXNC5L2CLBTUKP3GTIMYIXOJTESH73NCR7HWTI7TS36Z10SBH72XFHGC5NEX62K6K86QL4JBT0H46L1F04RTTXJ2VAA9PVOH1N6ZYUPZINYF9W824WYW3HAMT696YQYMNI56RFVJKPUS664H3T600AEJPCH5S6ZNBBJVVWNBT0FA841L4JVRXDNNXZACHR6T2W3Q8GKHI1WSUZFNW6LJH2MRIEP6N4HPQN5ADZ316L8PO7WYF63P1Q6T3M2GOPYK72BVPPA1ISSR3W0CUP7QHYMZ4VFP2PKC0K5ZBF7J7PDAB6OBLXWFJXM7OYHNJM1KRI4C9ZCNADWLMO3FC8VM6WQ14G7V12Q10UR3ZMID3A7SS9A1AI74R08OBYG5PVQP4DKC2736QI06WR8LU6K3YNYUI4P0RKZ0Y8W1POOUU6WS16ZLVPYE7J0M6QSI60AKPTRG939L0E94Z63EH8ZQ55LBNAFPB",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000048327661` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-016615.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016615.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000029621438</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016655</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000048327661</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016615</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000048509070</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016688</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000086723415</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016722</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016615**<br>**Test case IDs:** TC-016615, TC-016655, TC-016688, TC-016722<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016615** (BR57_TS1_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016655 (BR57_TS2_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016688 (BR57_TS3_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016722 (BR57_TS4_TC11) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-016615** (BR57_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016615.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016615.json>))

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
      "AccountNumber": "093435814428347434980869",
      "CardDiscretionaryBlockData": "514925858055354413680472895505262826411930758432892",
      "EncryptedPINBlockData": "62BF43700BE8FDD8275D96416E86C8F002E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166151",
      "ApprovalNumber": "6CO1TD",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "1349688035",
      "WICDiscountAmount": "0000000000000000000000000000000048327661",
      "WICProductData": "L36AGIPAWYVKJ39BFOSVYKGA179R5Y4D3E55W8DYKM75XVT7JGBT5EPVGA8YDD15BTX2MEZ4OYIPD54DYDV1WPMBKK6GMY74YUO0LUBVW8UJ5G13WBBMP3MZD0JSSCFNAQG6DQ50ASJZYUR9K043R5Z7ME04Q49BECF3DQXERY1GGB2EO7DJU5VT16XA0OKWHD8ENTCBCUPOTYREJGDEVD1CCV112VY5CMBS2ER5TUQ0XITL6IPOJF3LMTDAVOR7TFXOU87N5CMPBUWE9BDJ6ACYFR7BTRGFSZ4GYVOEVT15GGI02BXB039S79QCPQ867IB5JW8T5VM9AM3DW7Z343M83ESPV4LQJQKXDPPPF6VLNCMFWFXYX7SYJ48W10ZC56TY5QQ90W59TUG4UTOYOTB39H0B24KITDQ5WI1SGTO52AFT3L7WRP73RQ669I4QD69DJLOFTL3OH7PD4LNVMVXHQWMJQD0DG8KY1LZQP6DYPXXES3JTPLUUAKJGQO6514X7GX9JAC9PFZT4QXA0NX9A6CN8HUDPG75YV94RPE6HLBEV33YNOODV449GL8S7ASA7D8EK0Z1CF5GJC7NISI7BCQ719CBY53RQO8EKWY63F8REUPHW2CPTPYHRYB0DIA9D6FISOS0TJ5645NUVQTIRTS59WRL9V0X3T91XDEC91OOI1IBVHKO3LXEUT6CWVWNR0DHSPK14R1DQA423OJ74SGGCUE2CCZODI5GQHZ18G6MFA5T9X05UC2BNYWN44LNCM65RN6CWW4OX83SAF2RZ3AZFMV2IKA9DALVGSM2L1FO8T261F0E41HZBINZT51Z1S3B5V6B4TK73EXVRU0O8ZHJP1EM2WIP0TQPDACM6XBBKI0BMOUY9Q3HXGJ01Z54OLBTYWXHD0U07IACQ8ZMZ9OAA4ZMH26B5SHTJSDU1XSDC533FFCA4OQUGV8YZ7E4WY0ZCGAJPI5KVQ7W4A29MFKKX4F1GOOEAC84JCI3082OFLQVAMHVW2NWAD2ABSLI23CXQSEE73IH8HK5XB3UIRIWQOVHP5MXNEQXO5M2940GIACL6O7M6LSD63H5NBSUV69QT88AK93MYK61R70LPZGEAAIDGTPY0CRN7Z8GREGQ118XEMLIMFAUEQKE2X63SMDPNSASPVM7AY8KW6C80GGWOXF7B3FNH6B3NEOX19GLLUHNFWH1L9WLZKGEHH24E3RQSCTA91BEQZ8R7GC1GVXTFQCQKMZ4AFQHXXGDKSJMVPMGDGV8DK9AP1EWG4PVO9H4JA321FMOPWZZ9VI4CLI0QY4JD142R426T9B89TZRHW5BLVACJ3BT1M51R9DT1MH4838QRNNYPOGN6OJOIH96PZS5YNZ5A0BJUPPEZ6F1DZKMXEX5XGGRNQ1189B598GEGUOCUROUMT1PRT9B410X7F794QG9JUUM9JYFQQGASJO44WLS1AZTKIWY21HFN0HULDCBPEWX44R9H8F1JMDEQEAWDI568FE0X1DA78SMBJUYYJ0GXIGI73OMBSSVX0S4TTIV1KRHVH3W69B9HGI9XLW8HAXBHHEF0ZT2MLKCK10COOQWDWY8HG0DTU3NS3Y1C2RD627PK74A8F3H7XMXJCW108DZ3GMEWIN97B31GCOT9RX669DUWWMHP1EQUZ1JLQFV29NQFTQ8LC0NYWPLV28SW57UOAD5PU5HGQZUQSOHLV3KUFSKIGYUOO58CL0SLZAXHDMBHPYR0594141XA97Y324N41VVSSRJQRDI28OCT7GXHFUF4HIRIK1BVDHTYDLRJXZE410Z8S9IKA515OYA7GUL0JCJ2R8WNDIC2WI7BZ909AFKTNPYACECFFK5HEQ4W0VQZBWSDKM2V1SN3FQXU65XVA5VB6RET4T181OXXTI6J1AHU8H9HR1OO8MEAMRE2OJ8YXTRRXBSCABUFM8UIK974FFSM42UQN3HY98NL0HYZVMKNPYL3K3LPI331XO9L679EJ9NYJHG2EDJU07OYNMNEE8QUNAPNGM2OARQ7QCOALWE87JY9D02XQ87J9WLNLVYF4OQ07FYU99N0AI6W08WD5TD070N37Q8KMW86I9YUWU5E0GFABTQBW219AYLXXCJSA1LHPCU3NGRJ6TOMTKDVNL4TX9J1P4240XB8TG6E4GKYGBBO2E6R2R6T1YP1FAIM19JBKCMZL6EZIUKYL1TPUTUCVODYLFB3JEZHOEVF7BT7F52C7NQW6DWSFA70J6LU19IUB9VVM9OF9D5BQ8HP549OFRLYYKQTWBXLUXXYFFTXXYOAV7ZKP4DVH57BFHFGW0D77GSA3REMIFDRUA3KM7UIDXS841DXAZS60POITBX3NA2R0A2RDLGQABL5MPECMEIXBA4MPC9QYZUUILA7NB869RQOOWARLILNL5K9DDOKEPBPVSIK9ZM4FFII8N0ZSRX00US0RMBYD0S2RTDODIAMWH1S9ZMY7R2S3ZFC1BCGA3FO0RC8DJPJ6HMN2LD1U3AMKZHHAV48GXNC5L2CLBTUKP3GTIMYIXOJTESH73NCR7HWTI7TS36Z10SBH72XFHGC5NEX62K6K86QL4JBT0H46L1F04RTTXJ2VAA9PVOH1N6ZYUPZINYF9W824WYW3HAMT696YQYMNI56RFVJKPUS664H3T600AEJPCH5S6ZNBBJVVWNBT0FA841L4JVRXDNNXZACHR6T2W3Q8GKHI1WSUZFNW6LJH2MRIEP6N4HPQN5ADZ316L8PO7WYF63P1Q6T3M2GOPYK72BVPPA1ISSR3W0CUP7QHYMZ4VFP2PKC0K5ZBF7J7PDAB6OBLXWFJXM7OYHNJM1KRI4C9ZCNADWLMO3FC8VM6WQ14G7V12Q10UR3ZMID3A7SS9A1AI74R08OBYG5PVQP4DKC2736QI06WR8LU6K3YNYUI4P0RKZ0Y8W1POOUU6WS16ZLVPYE7J0M6QSI60AKPTRG939L0E94Z63EH8ZQ55LBNAFPB",  // ❌ ACTUAL "L36AGIPAWYVKJ39BFOSVYKGA179R5Y4D3E55W8DYKM75XVT7JGBT5EPVGA8YDD15BTX2MEZ4OYIPD54DYDV1WPMBKK6GMY74YUO0LUBVW8UJ5G13WBBMP3MZD0JSSCFNAQG6DQ50ASJZYUR9K043R5Z7ME04Q49BECF3DQXERY1GGB2EO7DJU5VT16XA0OKWHD8ENTCBCUPOTYREJGDEVD1CCV112VY5CMBS2ER5TUQ0XITL6IPOJF3LMTDAVOR7TFXOU87N5CMPBUWE9BDJ6ACYFR7BTRGFSZ4GYVOEVT15GGI02BXB039S79QCPQ867IB5JW8T5VM9AM3DW7Z343M83ESPV4LQJQKXDPPPF6VLNCMFWFXYX7SYJ48W10ZC56TY5QQ90W59TUG4UTOYOTB39H0B24KITDQ5WI1SGTO52AFT3L7WRP73RQ669I4QD69DJLOFTL3OH7PD4LNVMVXHQWMJQD0DG8KY1LZQP6DYPXXES3JTPLUUAKJGQO6514X7GX9JAC9PFZT4QXA0NX9A6CN8HUDPG75YV94RPE6HLBEV33YNOODV449GL8S7ASA7D8EK0Z1CF5GJC7NISI7BCQ719CBY53RQO8EKWY63F8REUPHW2CPTPYHRYB0DIA9D6FISOS0TJ5645NUVQTIRTS59WRL9V0X3T91XDEC91OOI1IBVHKO3LXEUT6CWVWNR0DHSPK14R1DQA423OJ74SGGCUE2CCZODI5GQHZ18G6MFA5T9X05UC2BNYWN44LNCM65RN6CWW4OX83SAF2RZ3AZFMV2IKA9DALVGSM2L1FO8T261F0E41HZBINZT51Z1S3B5V6B4TK73EXVRU0O8ZHJP1EM2WIP0TQPDACM6XBBKI0BMOUY9Q3HXGJ01Z54OLBTYWXHD0U07IACQ8ZMZ9OAA4ZMH26B5SHTJSDU1XSDC533FFCA4OQUGV8YZ7E4WY0ZCGAJPI5KVQ7W4A29MFKKX4F1GOOEAC84JCI3082OFLQVAMHVW2NWAD2ABSLI23CXQSEE73IH8HK5XB3UIRIWQOVHP5MXNEQXO5M2940GIACL6O7M6LSD63H5NBSUV69QT88AK93MYK61R70LPZGEAAIDGTPY0CRN7Z8GREGQ118XEMLIMFAUEQKE2X63SMDPNSASPVM7AY8KW6C80GGWOXF7B3FNH6B3NEOX19GLLUHNFWH1L9WLZKGEHH24E3RQSCTA91BEQZ8R7GC1GVXTFQCQKMZ4AFQHXXGDKSJMVPMGDGV8DK9AP1EWG4PVO9H4JA321FMOPWZZ9VI4CLI0QY4JD142R426T9B89TZRHW5BLVACJ3BT1M51R9DT1MH4838QRNNYPOGN6OJOIH96PZS5YNZ5A0BJUPPEZ6F1DZKMXEX5XGGRNQ1189B598GEGUOCUROUMT1PRT9B410X7F794QG9JUUM9JYFQQGASJO44WLS1AZTKIWY21HFN0HULDCBPEWX44R9H8F1JMDEQEAWDI568FE0X1DA78SMBJUYYJ0GXIGI73OMBSSVX0S4TTIV1KRHVH3W69B9HGI9XLW8HAXBHHEF0ZT2MLKCK10COOQWDWY8HG0DTU3NS3Y1C2RD627PK74A8F3H7XMXJCW108DZ3GMEWIN97B31GCOT9RX669DUWWMHP1EQUZ1JLQFV29NQFTQ8LC0NYWPLV28SW57UOAD5PU5HGQZUQSOHLV3KUFSKIGYUOO58CL0SLZAXHDMBHPYR0594141XA97Y324N41VVSSRJQRDI28OCT7GXHFUF4HIRIK1BVDHTYDLRJXZE410Z8S9IKA515OYA7GUL0JCJ2R8WNDIC2WI7BZ909AFKTNPYACECFFK5HEQ4W0VQZBWSDKM2V1SN3FQXU65XVA5VB6RET4T181OXXTI6J1AHU8H9HR1OO8MEAMRE2OJ8YXTRRXBSCABUFM8UIK974FFSM42UQN3HY98NL0HYZVMKNPYL3K3LPI331XO9L679EJ9NYJHG2EDJU07OYNMNEE8QUNAPNGM2OARQ7QCOALWE87JY9D02XQ87J9WLNLVYF4OQ07FYU99N0AI6W08WD5TD070N37Q8KMW86I9YUWU5E0GFABTQBW219AYLXXCJSA1LHPCU3NGRJ6TOMTKDVNL4TX9J1P4240XB8TG6E4GKYGBBO2E6R2R6T1YP1FAIM19JBKCMZL6EZIUKYL1TPUTUCVODYLFB3JEZHOEVF7BT7F52C7NQW6DWSFA70J6LU19IUB9VVM9OF9D5BQ8HP549OFRLYYKQTWBXLUXXYFFTXXYOAV7ZKP4DVH57BFHFGW0D77GSA3REMIFDRUA3KM7UIDXS841DXAZS60POITBX3NA2R0A2RDLGQABL5MPECMEIXBA4MPC9QYZUUILA7NB869RQOOWARLILNL5K9DDOKEPBPVSIK9ZM4FFII8N0ZSRX00US0RMBYD0S2RTDODIAMWH1S9ZMY7R2S3ZFC1BCGA3FO0RC8DJPJ6HMN2LD1U3AMKZHHAV48GXNC5L2CLBTUKP3GTIMYIXOJTESH73NCR7HWTI7TS36Z10SBH72XFHGC5NEX62K6K86QL4JBT0H46L1F04RTTXJ2VAA9PVOH1N6ZYUPZINYF9W824WYW3HAMT696YQYMNI56RFVJKPUS664H3T600AEJPCH5S6ZNBBJVVWNBT0FA841L4JVRXDNNXZACHR6T2W3Q8GKHI1WSUZFNW6LJH2MRIEP6N4HPQN5ADZ316L8PO7WYF63P1Q6T3M2GOPYK72BVPPA1ISSR3W0CUP7QHYMZ4VFP2PKC0K5ZBF7J7PDAB6OBLXWFJXM7OYHNJM1KRI4C9ZCNADWLMO3FC8VM6WQ14G7V12Q10UR3ZMID3A7SS9A1AI74R08OBYG5PVQP4DKC2736QI06WR8LU6K3YNYUI4P0RKZ0Y8W1POOUU6WS16ZLVPYE7J0M6QSI60AKPTRG939L0E94Z63EH8ZQ55LBNAFPB" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `L36AGIPAWYVKJ39BFOSVYKGA179R5Y4D3E55W8DYKM75XVT7JGBT5EPVGA8YDD15BTX2MEZ4OYIPD54DYDV1WPMBKK6GMY74YUO0LUBVW8UJ5G13WBBMP3MZD0JSSCFNAQG6DQ50ASJZYUR9K043R5Z7ME04Q49BECF3DQXERY1GGB2EO7DJU5VT16XA0OKWHD8ENTCBCUPOTYREJGDEVD1CCV112VY5CMBS2ER5TUQ0XITL6IPOJF3LMTDAVOR7TFXOU87N5CMPBUWE9BDJ6ACYFR7BTRGFSZ4GYVOEVT15GGI02BXB039S79QCPQ867IB5JW8T5VM9AM3DW7Z343M83ESPV4LQJQKXDPPPF6VLNCMFWFXYX7SYJ48W10ZC56TY5QQ90W59TUG4UTOYOTB39H0B24KITDQ5WI1SGTO52AFT3L7WRP73RQ669I4QD69DJLOFTL3OH7PD4LNVMVXHQWMJQD0DG8KY1LZQP6DYPXXES3JTPLUUAKJGQO6514X7GX9JAC9PFZT4QXA0NX9A6CN8HUDPG75YV94RPE6HLBEV33YNOODV449GL8S7ASA7D8EK0Z1CF5GJC7NISI7BCQ719CBY53RQO8EKWY63F8REUPHW2CPTPYHRYB0DIA9D6FISOS0TJ5645NUVQTIRTS59WRL9V0X3T91XDEC91OOI1IBVHKO3LXEUT6CWVWNR0DHSPK14R1DQA423OJ74SGGCUE2CCZODI5GQHZ18G6MFA5T9X05UC2BNYWN44LNCM65RN6CWW4OX83SAF2RZ3AZFMV2IKA9DALVGSM2L1FO8T261F0E41HZBINZT51Z1S3B5V6B4TK73EXVRU0O8ZHJP1EM2WIP0TQPDACM6XBBKI0BMOUY9Q3HXGJ01Z54OLBTYWXHD0U07IACQ8ZMZ9OAA4ZMH26B5SHTJSDU1XSDC533FFCA4OQUGV8YZ7E4WY0ZCGAJPI5KVQ7W4A29MFKKX4F1GOOEAC84JCI3082OFLQVAMHVW2NWAD2ABSLI23CXQSEE73IH8HK5XB3UIRIWQOVHP5MXNEQXO5M2940GIACL6O7M6LSD63H5NBSUV69QT88AK93MYK61R70LPZGEAAIDGTPY0CRN7Z8GREGQ118XEMLIMFAUEQKE2X63SMDPNSASPVM7AY8KW6C80GGWOXF7B3FNH6B3NEOX19GLLUHNFWH1L9WLZKGEHH24E3RQSCTA91BEQZ8R7GC1GVXTFQCQKMZ4AFQHXXGDKSJMVPMGDGV8DK9AP1EWG4PVO9H4JA321FMOPWZZ9VI4CLI0QY4JD142R426T9B89TZRHW5BLVACJ3BT1M51R9DT1MH4838QRNNYPOGN6OJOIH96PZS5YNZ5A0BJUPPEZ6F1DZKMXEX5XGGRNQ1189B598GEGUOCUROUMT1PRT9B410X7F794QG9JUUM9JYFQQGASJO44WLS1AZTKIWY21HFN0HULDCBPEWX44R9H8F1JMDEQEAWDI568FE0X1DA78SMBJUYYJ0GXIGI73OMBSSVX0S4TTIV1KRHVH3W69B9HGI9XLW8HAXBHHEF0ZT2MLKCK10COOQWDWY8HG0DTU3NS3Y1C2RD627PK74A8F3H7XMXJCW108DZ3GMEWIN97B31GCOT9RX669DUWWMHP1EQUZ1JLQFV29NQFTQ8LC0NYWPLV28SW57UOAD5PU5HGQZUQSOHLV3KUFSKIGYUOO58CL0SLZAXHDMBHPYR0594141XA97Y324N41VVSSRJQRDI28OCT7GXHFUF4HIRIK1BVDHTYDLRJXZE410Z8S9IKA515OYA7GUL0JCJ2R8WNDIC2WI7BZ909AFKTNPYACECFFK5HEQ4W0VQZBWSDKM2V1SN3FQXU65XVA5VB6RET4T181OXXTI6J1AHU8H9HR1OO8MEAMRE2OJ8YXTRRXBSCABUFM8UIK974FFSM42UQN3HY98NL0HYZVMKNPYL3K3LPI331XO9L679EJ9NYJHG2EDJU07OYNMNEE8QUNAPNGM2OARQ7QCOALWE87JY9D02XQ87J9WLNLVYF4OQ07FYU99N0AI6W08WD5TD070N37Q8KMW86I9YUWU5E0GFABTQBW219AYLXXCJSA1LHPCU3NGRJ6TOMTKDVNL4TX9J1P4240XB8TG6E4GKYGBBO2E6R2R6T1YP1FAIM19JBKCMZL6EZIUKYL1TPUTUCVODYLFB3JEZHOEVF7BT7F52C7NQW6DWSFA70J6LU19IUB9VVM9OF9D5BQ8HP549OFRLYYKQTWBXLUXXYFFTXXYOAV7ZKP4DVH57BFHFGW0D77GSA3REMIFDRUA3KM7UIDXS841DXAZS60POITBX3NA2R0A2RDLGQABL5MPECMEIXBA4MPC9QYZUUILA7NB869RQOOWARLILNL5K9DDOKEPBPVSIK9ZM4FFII8N0ZSRX00US0RMBYD0S2RTDODIAMWH1S9ZMY7R2S3ZFC1BCGA3FO0RC8DJPJ6HMN2LD1U3AMKZHHAV48GXNC5L2CLBTUKP3GTIMYIXOJTESH73NCR7HWTI7TS36Z10SBH72XFHGC5NEX62K6K86QL4JBT0H46L1F04RTTXJ2VAA9PVOH1N6ZYUPZINYF9W824WYW3HAMT696YQYMNI56RFVJKPUS664H3T600AEJPCH5S6ZNBBJVVWNBT0FA841L4JVRXDNNXZACHR6T2W3Q8GKHI1WSUZFNW6LJH2MRIEP6N4HPQN5ADZ316L8PO7WYF63P1Q6T3M2GOPYK72BVPPA1ISSR3W0CUP7QHYMZ4VFP2PKC0K5ZBF7J7PDAB6OBLXWFJXM7OYHNJM1KRI4C9ZCNADWLMO3FC8VM6WQ14G7V12Q10UR3ZMID3A7SS9A1AI74R08OBYG5PVQP4DKC2736QI06WR8LU6K3YNYUI4P0RKZ0Y8W1POOUU6WS16ZLVPYE7J0M6QSI60AKPTRG939L0E94Z63EH8ZQ55LBNAFPB` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'L36A'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-016615.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016615.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>BYUW8HLYZN30ENQJ7A4F7L1INII6XYSM3BSHAW9NZWKAP6TAIWTEAAGH7POQ08S13ZH947DMHBAMBNTYXGKNR7OTF8MIAQYGVJT784LGDO4WRFT483FZ3AWE6FOAXQHIZTF9GUEIB049JI72WDHY07W3HBXDNB43GX4WYGSNA4ARNEF6Y739DOO99YDOEJGBMRROKTEF2HT4Q7O7BQYHJCEPM12NC7G3OS4C1873OOJB8UGITMZBJCZKF7VOCNAT85BSW6N5CQ9RZGDY5RVBI4E6HEX0HO41ZUDYU286PHRU9V204LN87IYEJ9AT41OZ749JS3OOWVDJ1SJCZV249IOSYUJFC0QPCAJ2F0TSMPAB55T0INPLY0RBM7LBXPKO78RDPZ6K9V9WUJEKOP7VWCVRB0BB5CFE0Y760ORQDPB7HJCXNYZO0CPDIHAL567B1RAQS2205U3LS1H7BEW0YMF0DGDRRO77Q21F434MNY3OVWFTKKY2RVJO62VKW9EU8OUQHMHCSSCDHK7S0U9SS2W9TFA6KTRFN9WEPSK1DG0JONZSNHLXBUFXYIL5CMQ03REGKFXYGM6MJ797FBOAL3D42GLO07EL55ZHG6WBAOXN666PYS78BRKHLOBHKSYSK92QS3W64AEUA7ZNLY4E0KG5RZ0S8LPZC31SY4C1OI0HUAS2B1U5LHKCNNTNQKHSDEM1FXO96H7BA846PEP6TDH9Y67776I7K77YPONPLDW1ICVCIU26TA5YI3V6RT1CRI4Z9RG9HG2FCAZL2KUIVLFG4FLB3QDEAKY4LYS6Q10PTZKBIPCVX6KMSF5N0HFYUJHFU8GMPSSV7BF60D8WPKQRVTLF4ZBHSJYKSFR5HDCGV4J8ARIKU4JJ2M1AWXCALL3D0WZCX20ELKG18QGTL0XRWSHJ0KUQ2OVXFPZETNXYRNYOFW52PSEUFOCO3PUFVYESZ66TUYYPG7RK0DCDWFCV3VE8BYOK6BNYJ0S5KZV9Z4ZZXCDNG1PVYY045ZUPQIZ7C96EC9AAUT7UP1CFJJY4NS9N0G4J8X3RZ2FMF0IU6M5WE9OZXCT8EE9K4O0I26T815NT8DDR7D7RHVDY0BHNI36LCW144P94N3XKQESKV6XSBHHONCJXWDPDFMDSD0NK604BQQDF69TD3B85IF9JP2VKN0J6T6WL2SYWS2KUF7MTGM1ZMKXH32ID8U66RLQBOA90BDW1FE76WA35VINC84NKKJE6CY4BEHTO5339ON09JSJLBKY3RPE5EWEX1K0DKRL2JB7UXCZ9NHMYYDOZBED2PEXXQD95J2JZXTKA0E7C9BTLRA0EC7JNEJDG40AY1FTQ4D1FO93FF5LTH0H2YWYTEM4480R98DX1ANOESPSL5YC946W8B6I27YWKXDIONX62ILRHBU06JJXRY8HU6KA88OM7II1XB3FGZJ95QXIT9IRPJBINDYEGW236PCOYU4E9V0VV06QD16XTSNEALY4HIMFZ7IJ6JNPWLK29NDPK77498ANVQ3SQBI1RHKHNJMN9ZUMW3MB0DFVKAQGU5996FUB7TORSW6H2PAXEG52HKCVVX5ABZ4WR9PYUVW9S0DA0ZE03RUCVP5CDZJWTOMUHRT4B2DIJYBHABHHDE1P2PNHLUZLMYBZF1VMA95UJ0LBEUEJFZWSF8E5535EDCYCY1W4AVT9E95HCB4RJ9QT12ATF4FDIULFW94H5BRBC8KHRE3O8Z278ESV03QLZJP5SNTW7V354EKA7ZOIURYR4HHTW6EDYC02KUVNQC96QXLFBOF6WY6MF2K3WYCOYZVSPVOIW3U8FJZW6XQNU7LOTCW12MZZMO1V0KO3VLQ41HXKY8UQIWWC7GL9SZN6MPDDLIQ1KYMTLES9W9J0G0UXXUYYD0V4W24ZKDL0CI9REQ05O5TTZPHSFFRCC8T0987NG79TM6BMM61LUIK4R25KBZE3R43A4X2JABTA865WROCGHKYBI7AYLOOZUCOHA9TMWPDFEC0K1GC2XCLC1ICTTI3L0Z3LFCEVZ8VEV9SHYW44SMPK0ZXFY02HV0GQ2ISAFM9VINM4ZWGUCRJ4W8ICS086GEQMVJ9ZHJJNBSBI5O0KVXZZCZ5BH0REMK1IGKYPV0XLY685PLJC9ZC48ONRHHCXFEPKA78E7TM5NCOHTTPA656SW5B140SQLAW3UKI58U1ARN1LYNNPCJ9JLUGF1NFNNJR1T9NAPJV4QA94RRX7XOHGHYTFTXMTCJVFQVN4DTG6J32MAODW2923XLF9J58TUSJRLKWMIQOVZM75PVQEQ737RRZ0CJHJKOBKOSKISXO9JD0RK3M4UOBXKWGUF06R0HCMY3QN72RJJKQRGM9EY9RJO95MTLWNL5G1HYUE6QHKFM1GUKUZ1GTPD8842Z3X6A0DUKTDE9NL7M2S49E3DM08BRW0R0S4DFD5LJCAD0GG0NPLZ7AIQPWOK001BX8EYJ5S6G8H2VH0BXG4RBIY2HLVE1HRNCS7H8R8VZDQJUIGWBNF0Z62RBIRMVPZQ9I1YFTNS3QA4BZYTJTYG8DHVG3IEPKXDQC0XZWFAXM9X4ARHWPC8FL4FWSV51AQLKU1NHSN2MO4IC2LXMPU29OBNF7YERF9PXHFAUOMBZX1B6VF5F4VM6101EE4B63H19175KJD71HF69NZFB1GV5I6V4UOG397F19FZ7906O4ZWUVVBFVA70EF9JNF8IGT5FC6XZ2L0N7W8TGWP38V9FWKXVJV063Z4J085J3RY05MZQLSVDZ8A5KRTI3S1XF5TOXKTFGJHBZFCM8LBECN8DZ6S4F7C5MCTMIODDOW3L9NMIUATTQL81DTGFMA62Y5ZFXQFW58G0JP23T1LW3BS2XBAPEQGIYSZUXAFKDRCM1IDOHZYXSHZDUPIK3Q9U6ZRJ9GA9MJ1H75LMPGQ1SKLPBHL1FWFYBL669GD631GH0A2ZDDWJGRTQEWWVPB0A3BVN0OOFCC4Q</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016688</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>IMBMV0B4BCL2XSVTME9655EQV59KOYN3U27EOL468A5NUBY1Q9IJ3Q6DD50XYZQIE3PP5XCJ6ZX6E15MGQUSAJQDQTE7G7Q1Y9KPAI909DX4D4ROUS7UI4BXR8CCF5KHTY7VD6B8NPA5ZGDYQLBM6SJSA20UZAK2B1I4WTVAWSFNYHXZR3LM5MUCVO7VUVAF5QWO6K737Y52Y3B3YZVP2MKQ715JII8OLYI9H09N3LX9XPMTVQSUWBENR35QSL5UMF2GMQ0YCOXPHZ0DJ77EMKN1DKO8M48K1S88X2JQZAXJVG74D2VAXGHX77MZ89T002QLRN8S71ARCCVJ14XHK4HK1CFW0BPSI5QSI1RMY3GFTRG2S01KKWIYKA0MXWTHJJVCLE7J0AHG3HLQDD04KLSQWMKWS3QRT5OTCVXNGYFYD7AE7JV7L2AWIIFC5WF6VSMMQ5YR3XZ38X8L7DLMDVL1A1U3R781FLQUPPTJ9KKQ4SC4JPYDGC7PDYYABREQHRMLP40F5OHRVFV3GKFGEUYV562G1SDF9TK6QEH5FZC0BL55JY33UGF7JFAH8CKETYVD6B053UIKC9Q3JYIGF6YU91S6FUV99DALM6F0W3R5WZACJOJIT4H0IBMOZ4UNOCC6XGR1UTFG9O8VGXGULZ4SH5V4NY1R4KFQYH94OBU2FHNLR0YPR1KVMD26S0P421L953SVAXX20K5KRMX917B6U3SW4TDYWUZP56NUJ27PU3E8UQYEXF5O7R60EMSZYXUPG07NFL4DH0C86EEKZR0ABKIFUNUUWSIAHHRGRG2VUWXPOGNSBD828HX35ZGAO5V401RA5NMH8OQJUSL3YCSZTD0OWUKYH3X1Q6T8JONOMCAGE23DY02WXSDX37PMM8C8OXYPIGICB3F3JBAMZBOM5UMGF2O73QNIBF1D26LI0GCGGA9XJGIF9LZFU87U2U2AKOZL9X7J64GS1WHW7B2OY18GO6UQIVSCKW9OE6LCV322A2339QBSBWZICTX1OHLQ4N5TN89DH8BNAAYZS3WC0QAXB6SBSQC28Q1SCZXADQ84LBOX157SH1O462438LCB1599P7I226VQ3R3W7ABLE91YRTVH85TDOUZDS597PRV4IAOIGMTKRHA7IPCUHMUTY52H8PA88IUAJQ16HZDY2WT6D7HIIB2XNO4KTWY7R430R2I6C7LOHYZWT4CINB5JSV3IJ4VV1MAZVGO5MOOYZT6THCZAZFJGBV5KQP41RHUKSVS62CYVSADS0VLI6ZBS6O86RXECYGJPDYU9U311J7PISP0VI24TTAGY0YHOJ5L4LK0MQJMD01IV6L1ZGQVHKXQUA7C70GE7DU6F6L3EC2HT0X3A8BL9SJZ2W995GGUN3N8FLC5ZF1ML5MCSJQ1OL7EPEWZKBNBAU2CG03T30OL5EZ3RFPYPT5D4GH1WSHP92OY0I4UC6HVQYOCXVVUB7T1V12WXLYS324V3ML3G0G8G7MLQC0SPYW4PCSX6WUNBG3BOQ1M3I3NCSTE6AZBKU3ADZGYHLBSR31ISXJI8QTUQJ4O77850W15ZS2ZYXPN11VS2ZHF75LXESMDR8TN4W2NZARLLNE76ANKJ1RVDZMJ86KJ2ZMHDARXSNHSBPX1VZBD2L906LQFIWCMGBA8EK0SV7RMGE0S0L98EPCH8Z5D9JDUMXKWVG9IA0PJLXOO16WX0JOS4KNJVK98N4VICIY8MCTHWNG6167R5KA4ADKY2TBVVMWR9ELF1TBDMSPH9XG4N21SE2GX5UAB97CTYTPVMIA62MQW8ZX66ZMJQ8O4F8JSGLYFG8N2E2D8R3CI1INYWB7O7LEXUA0936ZOZKQZJ3UGLUHVAK2BJRU1XG5XAC2BLM44DJOQY91WE84Q83WS2CV3U8D4YZ5LZL941RDUN6XDT8JCHMBIE729QE2IXWSBHKCT5MAZ1PAHQ6SJECZD922J0YW6BM7BEW35O82H1RW64AU264YN9GAEZTO599BYAK2ISWJLPS5KDDU6EJQP1O3U5PCZWOBN2R44K47XE2VEG8E5R8G5SDA5VV7ALLFETLYNPSM8LU6JW4N78BD93EKOQUDUJTDUI8B5NVHYJGFICZ69K5YNYL1IPBTT4KMM6UAC5FKQ9YDG3K4O74AGJWAUUTAENPNBO6HQH67MBWE8F2CGEYITEBXDYD1HUUJNIVKU5OGFN49MODBZU1QAPEBM637CFR56CSFEYZ4LMXIRW6K0VQ07WQVVME093O9EFWRDJNDRW5MTG1ULXCSJPMCCLRVNXUYPSOCAKK2NOEQNCQJHT7LMYPLXHG5JW84L15CAJ8I6KCJMF4AVA1ORPMIBPZCIBG315NLON6PTNFW17VFUBV03ZRONUW2ZKFQUQXBUGBM6SDNUCVTLIKZ6S89OA4ES2WH7WWKI0X5MED89529KWDFK7BZZ19P89BY6YKUEBVYN9M23MN54OIIKIEH3BPLFLOXKEODOICKWF9QDJCDKP2U25GPJ2PT4GNTXZJMCDGXF3CQUSK73E9ZSSIS3N0IARXGIKY4IFK9SWX7YYKC4NINAB9GDFVJ28251BPJQJPK7SY235VFJMFH0LF0L3P0WYBEX8MQMM6KFCTD8L11QS8F3FBSDL5HT4PETIF1W179PQVXN721A8GI7MPUPX9GBJWA1A5KDIODA6WW3ZE7MLLSZWTZEF51GDFSELG8GN610184HD096KPD5OHKIDA4BTIIBOG4GOAIY18ODDA7SMBYZL34D5C7D65X0AU1BSXG3VGQ4WHTBQR4E1NF5G38SR573DQIVA6EO29KTO0CYQ4X5MAZ92RSDEHCW7XMTJGTGRXHWSQ16DMAPMCUQIDZ3HCANTU7PDE527ZCUZFRHZ32D84M3WEY44SGMZ4679DTR0XONGB7KCZGU1H5C4MP3WX3X4EB2RF8ADZSB09H35RMJV0A8I5287OXOFHKOOBYONTAFMFUPFQZLT3HCHA</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016722</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>L36AGIPAWYVKJ39BFOSVYKGA179R5Y4D3E55W8DYKM75XVT7JGBT5EPVGA8YDD15BTX2MEZ4OYIPD54DYDV1WPMBKK6GMY74YUO0LUBVW8UJ5G13WBBMP3MZD0JSSCFNAQG6DQ50ASJZYUR9K043R5Z7ME04Q49BECF3DQXERY1GGB2EO7DJU5VT16XA0OKWHD8ENTCBCUPOTYREJGDEVD1CCV112VY5CMBS2ER5TUQ0XITL6IPOJF3LMTDAVOR7TFXOU87N5CMPBUWE9BDJ6ACYFR7BTRGFSZ4GYVOEVT15GGI02BXB039S79QCPQ867IB5JW8T5VM9AM3DW7Z343M83ESPV4LQJQKXDPPPF6VLNCMFWFXYX7SYJ48W10ZC56TY5QQ90W59TUG4UTOYOTB39H0B24KITDQ5WI1SGTO52AFT3L7WRP73RQ669I4QD69DJLOFTL3OH7PD4LNVMVXHQWMJQD0DG8KY1LZQP6DYPXXES3JTPLUUAKJGQO6514X7GX9JAC9PFZT4QXA0NX9A6CN8HUDPG75YV94RPE6HLBEV33YNOODV449GL8S7ASA7D8EK0Z1CF5GJC7NISI7BCQ719CBY53RQO8EKWY63F8REUPHW2CPTPYHRYB0DIA9D6FISOS0TJ5645NUVQTIRTS59WRL9V0X3T91XDEC91OOI1IBVHKO3LXEUT6CWVWNR0DHSPK14R1DQA423OJ74SGGCUE2CCZODI5GQHZ18G6MFA5T9X05UC2BNYWN44LNCM65RN6CWW4OX83SAF2RZ3AZFMV2IKA9DALVGSM2L1FO8T261F0E41HZBINZT51Z1S3B5V6B4TK73EXVRU0O8ZHJP1EM2WIP0TQPDACM6XBBKI0BMOUY9Q3HXGJ01Z54OLBTYWXHD0U07IACQ8ZMZ9OAA4ZMH26B5SHTJSDU1XSDC533FFCA4OQUGV8YZ7E4WY0ZCGAJPI5KVQ7W4A29MFKKX4F1GOOEAC84JCI3082OFLQVAMHVW2NWAD2ABSLI23CXQSEE73IH8HK5XB3UIRIWQOVHP5MXNEQXO5M2940GIACL6O7M6LSD63H5NBSUV69QT88AK93MYK61R70LPZGEAAIDGTPY0CRN7Z8GREGQ118XEMLIMFAUEQKE2X63SMDPNSASPVM7AY8KW6C80GGWOXF7B3FNH6B3NEOX19GLLUHNFWH1L9WLZKGEHH24E3RQSCTA91BEQZ8R7GC1GVXTFQCQKMZ4AFQHXXGDKSJMVPMGDGV8DK9AP1EWG4PVO9H4JA321FMOPWZZ9VI4CLI0QY4JD142R426T9B89TZRHW5BLVACJ3BT1M51R9DT1MH4838QRNNYPOGN6OJOIH96PZS5YNZ5A0BJUPPEZ6F1DZKMXEX5XGGRNQ1189B598GEGUOCUROUMT1PRT9B410X7F794QG9JUUM9JYFQQGASJO44WLS1AZTKIWY21HFN0HULDCBPEWX44R9H8F1JMDEQEAWDI568FE0X1DA78SMBJUYYJ0GXIGI73OMBSSVX0S4TTIV1KRHVH3W69B9HGI9XLW8HAXBHHEF0ZT2MLKCK10COOQWDWY8HG0DTU3NS3Y1C2RD627PK74A8F3H7XMXJCW108DZ3GMEWIN97B31GCOT9RX669DUWWMHP1EQUZ1JLQFV29NQFTQ8LC0NYWPLV28SW57UOAD5PU5HGQZUQSOHLV3KUFSKIGYUOO58CL0SLZAXHDMBHPYR0594141XA97Y324N41VVSSRJQRDI28OCT7GXHFUF4HIRIK1BVDHTYDLRJXZE410Z8S9IKA515OYA7GUL0JCJ2R8WNDIC2WI7BZ909AFKTNPYACECFFK5HEQ4W0VQZBWSDKM2V1SN3FQXU65XVA5VB6RET4T181OXXTI6J1AHU8H9HR1OO8MEAMRE2OJ8YXTRRXBSCABUFM8UIK974FFSM42UQN3HY98NL0HYZVMKNPYL3K3LPI331XO9L679EJ9NYJHG2EDJU07OYNMNEE8QUNAPNGM2OARQ7QCOALWE87JY9D02XQ87J9WLNLVYF4OQ07FYU99N0AI6W08WD5TD070N37Q8KMW86I9YUWU5E0GFABTQBW219AYLXXCJSA1LHPCU3NGRJ6TOMTKDVNL4TX9J1P4240XB8TG6E4GKYGBBO2E6R2R6T1YP1FAIM19JBKCMZL6EZIUKYL1TPUTUCVODYLFB3JEZHOEVF7BT7F52C7NQW6DWSFA70J6LU19IUB9VVM9OF9D5BQ8HP549OFRLYYKQTWBXLUXXYFFTXXYOAV7ZKP4DVH57BFHFGW0D77GSA3REMIFDRUA3KM7UIDXS841DXAZS60POITBX3NA2R0A2RDLGQABL5MPECMEIXBA4MPC9QYZUUILA7NB869RQOOWARLILNL5K9DDOKEPBPVSIK9ZM4FFII8N0ZSRX00US0RMBYD0S2RTDODIAMWH1S9ZMY7R2S3ZFC1BCGA3FO0RC8DJPJ6HMN2LD1U3AMKZHHAV48GXNC5L2CLBTUKP3GTIMYIXOJTESH73NCR7HWTI7TS36Z10SBH72XFHGC5NEX62K6K86QL4JBT0H46L1F04RTTXJ2VAA9PVOH1N6ZYUPZINYF9W824WYW3HAMT696YQYMNI56RFVJKPUS664H3T600AEJPCH5S6ZNBBJVVWNBT0FA841L4JVRXDNNXZACHR6T2W3Q8GKHI1WSUZFNW6LJH2MRIEP6N4HPQN5ADZ316L8PO7WYF63P1Q6T3M2GOPYK72BVPPA1ISSR3W0CUP7QHYMZ4VFP2PKC0K5ZBF7J7PDAB6OBLXWFJXM7OYHNJM1KRI4C9ZCNADWLMO3FC8VM6WQ14G7V12Q10UR3ZMID3A7SS9A1AI74R08OBYG5PVQP4DKC2736QI06WR8LU6K3YNYUI4P0RKZ0Y8W1POOUU6WS16ZLVPYE7J0M6QSI60AKPTRG939L0E94Z63EH8ZQ55LBNAFPB</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016615</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>ZH04U1JBGI8AGNS5FIXNBUVAVH5E7WCOHMLHHIXJ8MI63MWPZMVZQXKLLQISGN9QAHR88OXZVQHUFCASIK4HYLMM5A5OCGDWQQ3EB4C69CNQRGZKACJQOALD26S24YL94AHL603O7JH8LDTE1EDCFSW48ENBCM80FBGDJCQPDG9OGDPEWO8DZR2U0ALU2MSPBW0XWDSYSZA2PZAWKEMD3HKU9MJ8CDGKV0H2ZEQRRAUGYS3N0NYRFQDKLGBDX9E3AQ9WI06HK3IM0MWMONPS7MZ9Y4DT654VUL9W2V1SQCYGL8NVOF09Z2IVANV2LVRB9U3TWPYN0WQSL0C88U2461JVHYP5C2KGV5Q1WO3NGNU7E48LSLEX2PPFD49XRN6D5UZAIU5ANI2FCF6TPI7V3QWGDYCD3JUVY3VJW59130ZPAPHFHVBSG92HIB53GRZRSZ59ZMHJ5OBB8BZAWRSM09GIV9XH4YDKV9NO7JQ9O49VIV9N47JQHIJMO5A2BPOMBHSJ6LPO4J9Y248955SWNL1VGE71S4JI1CXBJKW9NZJL5TMKWFI0ZA4X961U2TDQMT3PZO900GMYYDV5WH0QFOB8OX0O4W2JHR0E4L0RK8HLL7AL8VIB0N1HP5XF02L9UG8I3X4MSA0IKJT46CJS7OZ8Q2HZBIGCJSEVQ8U8CQ91A6U2PSNHVMXLDDUNRBBX4CJ381B8AYRZRWWG6IR66PQ0QFWZD0CU8EAAB4IBY6C3N8QXAHL3E4ICQ1DN8AOZBQ1NQIB2HQM6C0F21LIXFND40RMMZKUAMHLJNUWQXP93MGPLMWCVHPCHLE6S4BB8UP0ALERQCDPHIFZQKRBZT4RAIABKSC7385ZJEPX99XYNDUTSE30P8EOQ0S7SQH6TLZOE0QI6RTL3D9W9RC26JWB03U3W52UU2V4K4B9EOXWES0H7MLAGPBCG3QZYC3DRPKB8P86IFSIAWNYS2SZR7O84OJ1JJRFYXZVFXY2HHRW4J09AOW050X6NTMR5FQ3X1UNJ1PLMH97W1OULROTIUUWDR028SEQQISKNKWBIOQI7X7CXESDKIMIM685I6YDNR47IOMORLD3CJLPNACK8IB4MKV9Q7XDH71Y14AUY12LM5VNT4QMBK5NE0RO0D4HDQZ222A72VEY0PMS31HBQH8IY3MP0BH9NDX1QWQXKWCV7O4RNY8OUVFTP5Q7CS56AECE3L4SUCEVINQ65V2ZDMM4JGUL8Q5IIAY5SG5EKV7LFX45FDL8ESPR0ECB86W4DNVJAQAS81JC99CB3C0W9C0JN00NTTA377VK51O4OUPZIF41CKBN6ZEKU0VNP5PGLRYKRGPA5I7C2PGC4YM1KY6HTON34DIQ6J09FPW1AEQJ2216JWPNFNR6FCLKI6ALKIO5Q2I1LPP6N9HG3N8MS7T70UFCG025ARFIR7M9D81R4GB9OS96HA8RQHUA4KF7Z8Y3FDYVDG7ADGMQ7ITAYJBU4UCKZ7RY2INW2HP960JE48ZW0HKDBEFRAUKVOB775S1UNUPSQ8YSZWU84IO1DYAUUFO59JL3WQ3C6ZJ6IAX2I6FMYGYEDCZB8WY8WL53SNTFAES4MXT4UAMA0KXFVJVW84BKG45R9S99TG2YZDVQ716ATUB6XU1O46L2V6NO6T4Q2F9VIJIDRIO63KMFA3SS63T7SEAH4KTZF9883FOKPFEBFFMWGFS4T33V4QV6U6JQY8FGHTLBRWT1RUQH3G9ZQUI6KHMEQ75J6X1346QZMQ7ZMSKBTGZEMO6FYK95WZ5C7BN3US5O2BJOV88DLL7CI9UTTT8EDU7BXO5TAF9T0I57LHKQ2ZWLFPYQK009XXJ12UJ2SQP71TJUCG9PB7L04J3P8ZO4FVUUQ49MF2MBOPQ1F5FFDL7SI46BG18TJN8V0ZLN58B75NYGCO4GCE89CSC3NDKCA66TW3WBD0RJX7WG5Q2MSX7Z3YEAI9NVY02FE82L1AK7XPF6XV4L8UG5UE2M3TH4WF2BHL3PE9KIVH45OUGVN57RQRXN0SJCJ5JQCOYRP1BUC0TLSMTTTH2U9Q89JMTWMJ5I1BALN166CCBZ9214U5NU1MEA6CZURQ8I1BSLA24Z9L07AOACQVZ4PX42BCVTQA763B5RDUGDPH8MYKVHM6CDOAUCPL3YOSNWT6K3V78XHXGYF5BXQLCCDIAKNQSHE1O28SJG3W9XZ4KL38JIPTKC5MAK3LEIJBELV1QLFLLT8IFMKNK7TCTM6YASYPLC95TNDD0DR23YQ1T5V5Y8KL4B0EPL0E6Y8Q9M48TEFWD9X8ZOS8IA9XOHXLD583RQ0EU6NBU1RZJBFBMYVUWLXCI4GPJV2VUQLA2Y9PA7K3JJXWG9DY5KZKVQA3OYL1HZ3ZK8N99W8GQPINA14IFJEDBPNRNN9F8EW2VS5RZBIKSOMK5GC1YOLFMEGDWYIGU9AOPUNP4T1INVJQ1DJRIB6IGTHCGGLJYX2D9FURP0O4WTB5CPMVWKFKD5VRJB8RJ2RFL9HKR7E2YHBWBU5N2H65D8RS50UOMYVB8WWJERTA4XEQPQEVA71SIAYDK2U18PFQ322PHD64VC9XGJQOU0Z3L1ZMBGAW5LYCK7SWUAB4J3J79ODSW82ZAPEWWEA4C5GAHAQO08OA3344I2TX5ULMRBQ88KS93ZPS2ZNVSLHYRUVYKB5RSJXS38FVMGSDRV4RIOT7TVGPI0OWHDX51ZNLLIJ6N3I69CBL6J20HLJFQ9YSMVB1QD2H22K4ZYPCCBJ4TY3IMMOO6QDVCXY7OY9TNJ47CAG8BFIQBZII5D4ALZF5CRNNH8TGFAHSZHN9O2JE0X2KLKB21JJ847J8FM8OIAM8GBTJHG86SUCR77X27RIX9OT683BTHX68VXLGDJI2HB6R6KO2DWGY396F79FMIF29UC4RWDWYRRRXFW3J5BV2WCTM1WECBOAG3RR003EEG3HFO9JH11Q4JBPAA7ZUVKK4</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016655</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016634**<br>**Test case IDs:** TC-016634, TC-016672, TC-016706, TC-016740<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016634** (BR57_TS1_TC27) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016672 (BR57_TS2_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016706 (BR57_TS3_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016740 (BR57_TS4_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-016634** (BR57_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016634.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016634.json>))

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
      "AccountNumber": "240819862179702563530785",
      "CardDiscretionaryBlockData": "105367020645900815369341671015130437803976812665566",
      "EncryptedPINBlockData": "5A0108286B696010EB1FBD8F2D6954AD8CE9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166341",
      "ApprovalNumber": "6CO1TD",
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
          "VariableInformation": "8084"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-016634.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016634.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-016634, TC-016672, TC-016706, TC-016740</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-016724**<br>**Test case IDs:** TC-016724<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-016724** (BR57_TS4_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-016724** (BR57_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016724.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016724.json>))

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
      "AccountNumber": "796925473647223491346827",
      "CardDiscretionaryBlockData": "830068522153498314568175160318582992221048056354098",
      "EncryptedPINBlockData": "19FEC1D2F1F2268B0E061DCD384A015EE5F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167241",
      "ApprovalNumber": "GANWE8",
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
      "TokenPANSuffix": "5250",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-016724.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016724.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-016724</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-016635**<br>**Test case IDs:** TC-016635..TC-016639<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-016635** (BR57_TS1_TC28) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016636 (BR57_TS1_TC29) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016637 (BR57_TS1_TC30) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016638 (BR57_TS1_TC31) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016639 (BR57_TS1_TC32) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-016635** (BR57_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-016635.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016635.json>))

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
      "AccountNumber": "127497882655075367369144",
      "CardDiscretionaryBlockData": "408993020109857954425206096857600059062125208746357",
      "EncryptedPINBlockData": "2D72F504D1FA043B7B5CE89C3ED7A756A944",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166351",
      "ApprovalNumber": "6CO1TD",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016636</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016635</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016639</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016637</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016638</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-016741**<br>**Test case IDs:** TC-016619, TC-016621, TC-016627, TC-016635..TC-016639, TC-016657, TC-016659, TC-016665, TC-016691, TC-016693, TC-016699, TC-016725, TC-016727, TC-016733, TC-016741..TC-016745, TC-016747..TC-016767, TC-016769..TC-016780<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-016619 (BR57_TS1_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016621 (BR57_TS1_TC17) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016627 (BR57_TS1_TC23) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016635 (BR57_TS1_TC28) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016636 (BR57_TS1_TC29) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016637 (BR57_TS1_TC30) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016638 (BR57_TS1_TC31) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016639 (BR57_TS1_TC32) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016657 (BR57_TS2_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016659 (BR57_TS2_TC14) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016665 (BR57_TS2_TC20) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016691 (BR57_TS3_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016693 (BR57_TS3_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016699 (BR57_TS3_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016725 (BR57_TS4_TC13) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016727 (BR57_TS4_TC15) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016733 (BR57_TS4_TC21) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-016741** (BR57_TS5_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016742 (BR57_TS5_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-016743 (BR57_TS5_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016744 (BR57_TS5_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016745 (BR57_TS5_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016747 (BR57_TS6_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016748 (BR57_TS6_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016749 (BR57_TS6_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016750 (BR57_TS6_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016751 (BR57_TS6_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016752 (BR57_TS6_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016753 (BR57_TS7_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016754 (BR57_TS7_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016755 (BR57_TS7_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016756 (BR57_TS7_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016757 (BR57_TS7_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016758 (BR57_TS7_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016759 (BR57_TS8_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016760 (BR57_TS8_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016761 (BR57_TS8_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016762 (BR57_TS8_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016763 (BR57_TS8_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016764 (BR57_TS8_TC7) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016765 (BR57_TS9_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016766 (BR57_TS9_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-016767 (BR57_TS9_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016769 (BR57_TS10_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016770 (BR57_TS10_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016771 (BR57_TS10_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016772 (BR57_TS10_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016773 (BR57_TS11_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-016774 (BR57_TS11_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016775 (BR57_TS11_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016776 (BR57_TS11_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016777 (BR57_TS12_TC1) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016778 (BR57_TS12_TC2) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016779 (BR57_TS12_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016780 (BR57_TS12_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-016741** (BR57_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-016741.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016741.json>))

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
      "AccountNumber": "850760332972736776072703",
      "CardDiscretionaryBlockData": "440411321427255601286265555938722251324848218873765",
      "EncryptedPINBlockData": "E40657EFF880DC77F4C297F0437119A785AE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167411",
      "ApprovalNumber": "I4TTPE",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-016741.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016741.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-016619 (step 2), TC-016621 (step 2), TC-016627 (step 2), TC-016635, TC-016636, TC-016637, TC-016638, TC-016639, TC-016657 (step 2), TC-016659 (step 2), TC-016665 (step 2), TC-016691 (step 2), TC-016693 (step 2), TC-016699 (step 2), TC-016725 (step 2), TC-016727 (step 2), TC-016733 (step 2), TC-016741, TC-016742, TC-016743, TC-016743 (step 2), TC-016744, TC-016744 (step 2), TC-016745, TC-016747, TC-016748, TC-016749, TC-016749 (step 2), TC-016750, TC-016750 (step 2), TC-016751, TC-016752, TC-016753, TC-016754, TC-016755, TC-016755 (step 2), TC-016756, TC-016756 (step 2), TC-016757, TC-016758, TC-016759, TC-016760, TC-016761, TC-016761 (step 2), TC-016762, TC-016762 (step 2), TC-016763, TC-016764, TC-016765, TC-016766, TC-016767, TC-016769, TC-016770, TC-016771, TC-016772, TC-016773, TC-016774, TC-016775, TC-016776, TC-016777, TC-016778, TC-016779, TC-016780</td></tr></tbody></table>

</details>

---

## Defect 11: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-016632**<br>**Test case IDs:** TC-016632, TC-016670, TC-016704, TC-016738<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016632** (BR57_TS1_TC26) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016670 (BR57_TS2_TC24) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016704 (BR57_TS3_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016738 (BR57_TS4_TC25) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-016632** (BR57_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016632.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016632.json>))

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
      "AccountNumber": "240819862179702563530785",
      "CardDiscretionaryBlockData": "105367020645900815369341671015130437803976812665566",
      "EncryptedPINBlockData": "5A0108286B696010EB1FBD8F2D6954AD8CE9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166321",
      "ApprovalNumber": "6CO1TD",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-016632.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016632.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-016632, TC-016670, TC-016704, TC-016738</td></tr></tbody></table>

</details>

---

## Defect 12: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-016606**<br>**Test case IDs:** TC-016606, TC-016680, TC-016714<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-016606** (BR57_TS1_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016680 (BR57_TS3_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016714 (BR57_TS4_TC6) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-016606** (BR57_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016606.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016606.json>))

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
      "AccountNumber": "240819862179702563530785",
      "CardDiscretionaryBlockData": "105367020645900815369341671015130437803976812665566",
      "EncryptedPINBlockData": "5A0108286B696010EB1FBD8F2D6954AD8CE9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "166061",
      "ApprovalNumber": "6CO1TD",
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
          "VariableInformation": "86681620"  // ❌ ACTUAL "86681620" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `86681620` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '86681620' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-016606.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016606.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>58479088</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016680</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>84748564</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016714</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>86681620</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016606</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-016724**<br>**Test case IDs:** TC-016724<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-016724** (BR57_TS4_TC12) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-016724** (BR57_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016724.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016724.json>))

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
      "AccountNumber": "796925473647223491346827",
      "CardDiscretionaryBlockData": "830068522153498314568175160318582992221048056354098",
      "EncryptedPINBlockData": "19FEC1D2F1F2268B0E061DCD384A015EE5F7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167241",
      "ApprovalNumber": "GANWE8",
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
      "TokenPANSuffix": "5250",  // ❌ ACTUAL "5250" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `5250` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-016724.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016724.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>5250</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-016724</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-016743**<br>**Test case IDs:** TC-016743..TC-016744, TC-016749..TC-016750, TC-016755..TC-016756, TC-016761..TC-016762<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-016743** (BR57_TS5_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016744 (BR57_TS5_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016749 (BR57_TS6_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016750 (BR57_TS6_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016755 (BR57_TS7_TC3) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016756 (BR57_TS7_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016761 (BR57_TS8_TC4) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016762 (BR57_TS8_TC5) - BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016743** (BR57_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-016743.step1.return.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016743.step1.return.json>))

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
      "AccountNumber": "457414344146817929701274",
      "CardDiscretionaryBlockData": "037586487853383739175583350198600733429482646655740",
      "EncryptedPINBlockData": "1E9759DF11C86063B9CEC1517C6FE4858726",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167431",
      "ApprovalNumber": "8PVGN6",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-016743.step2.void-return.json](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_data/TD-TC-016743.step2.void-return.json>))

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
      "AccountNumber": "457414344146817929701274",
      "CardDiscretionaryBlockData": "037586487853383739175583350198600733429482646655740",
      "EncryptedPINBlockData": "E978D468CB2F10BB3C25DB92EF073B948FCD",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167431",
      "ApprovalNumber": "QVDR94",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/walmart_mdex_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-016743 (step 2), TC-016744 (step 2), TC-016749 (step 2), TC-016750 (step 2), TC-016755 (step 2), TC-016756 (step 2), TC-016761 (step 2), TC-016762 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011738Z` · 2026-12-13 01:17 UTC
