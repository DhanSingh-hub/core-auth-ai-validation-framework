# Full-run-11_Dec - a_toda_hora_banco_popular_ebt (BR38 BUYPASS ATL105 A Toda Hora Banco Popular EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/a_toda_hora_banco_popular_ebt](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt>) - BR `a_toda_hora_banco_popular_ebt` (BR38 BUYPASS ATL105 A Toda Hora Banco Popular EBT, build `full-atl105-88470c566c`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-012621**<br>**Test case IDs:** TC-012621..TC-012622, TC-012624..TC-012626, TC-012628..TC-012629, TC-012633..TC-012637, TC-012639..TC-012651, TC-012654, TC-012656..TC-012663, TC-012665..TC-012667, TC-012669..TC-012670, TC-012674..TC-012677, TC-012679..TC-012689, TC-012691..TC-012692, TC-012694..TC-012696, TC-012698..TC-012700, TC-012702..TC-012703, TC-012707..TC-012710, TC-012712..TC-012723, TC-012725..TC-012726, TC-012728..TC-012730, TC-012732..TC-012734, TC-012736..TC-012737, TC-012741..TC-012744, TC-012746..TC-012757, TC-012759..TC-012760, TC-012762..TC-012767, TC-012769..TC-012789, TC-012791..TC-012802<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-012621** (BR38_TS1_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-012622 (BR38_TS1_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-012624 (BR38_TS1_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-012625 (BR38_TS1_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-012626 (BR38_TS1_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-012628 (BR38_TS1_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012629 (BR38_TS1_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-012633 (BR38_TS1_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-012634 (BR38_TS1_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-012635 (BR38_TS1_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-012636 (BR38_TS1_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-012637 (BR38_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-012639 (BR38_TS1_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-012640 (BR38_TS1_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-012641 (BR38_TS1_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012642 (BR38_TS1_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-012643 (BR38_TS1_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012644 (BR38_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-012645 (BR38_TS1_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-012646 (BR38_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-012647 (BR38_TS1_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-012648 (BR38_TS1_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-012649 (BR38_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012650 (BR38_TS1_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012651 (BR38_TS1_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012654 (BR38_TS1_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012656 (BR38_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012657 (BR38_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012658 (BR38_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012659 (BR38_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012660 (BR38_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-012661 (BR38_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-012662 (BR38_TS2_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012663 (BR38_TS2_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012665 (BR38_TS2_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012666 (BR38_TS2_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012667 (BR38_TS2_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012669 (BR38_TS2_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012670 (BR38_TS2_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012674 (BR38_TS2_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012675 (BR38_TS2_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012676 (BR38_TS2_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012677 (BR38_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012679 (BR38_TS2_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012680 (BR38_TS2_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012681 (BR38_TS2_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012682 (BR38_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012683 (BR38_TS2_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012684 (BR38_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012685 (BR38_TS2_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012686 (BR38_TS2_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012687 (BR38_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012688 (BR38_TS2_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012689 (BR38_TS2_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012691 (BR38_TS2_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012692 (BR38_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012694 (BR38_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012695 (BR38_TS3_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012696 (BR38_TS3_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012698 (BR38_TS3_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012699 (BR38_TS3_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012700 (BR38_TS3_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012702 (BR38_TS3_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012703 (BR38_TS3_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012707 (BR38_TS3_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012708 (BR38_TS3_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012709 (BR38_TS3_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012710 (BR38_TS3_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012712 (BR38_TS3_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-012713 (BR38_TS3_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012714 (BR38_TS3_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012715 (BR38_TS3_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012716 (BR38_TS3_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012717 (BR38_TS3_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012718 (BR38_TS3_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012719 (BR38_TS3_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012720 (BR38_TS3_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012721 (BR38_TS3_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012722 (BR38_TS3_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012723 (BR38_TS3_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012725 (BR38_TS3_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012726 (BR38_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012728 (BR38_TS3_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012729 (BR38_TS4_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012730 (BR38_TS4_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012732 (BR38_TS4_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012733 (BR38_TS4_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012734 (BR38_TS4_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012736 (BR38_TS4_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012737 (BR38_TS4_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012741 (BR38_TS4_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012742 (BR38_TS4_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012743 (BR38_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012744 (BR38_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012746 (BR38_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-012747 (BR38_TS4_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012748 (BR38_TS4_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012749 (BR38_TS4_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012750 (BR38_TS4_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012751 (BR38_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012752 (BR38_TS4_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012753 (BR38_TS4_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012754 (BR38_TS4_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012755 (BR38_TS4_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012756 (BR38_TS4_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012757 (BR38_TS4_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012759 (BR38_TS4_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012760 (BR38_TS4_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012762 (BR38_TS4_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012763 (BR38_TS5_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-012764 (BR38_TS5_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-012765 (BR38_TS5_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012766 (BR38_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012767 (BR38_TS5_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012769 (BR38_TS6_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012770 (BR38_TS6_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012771 (BR38_TS6_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012772 (BR38_TS6_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012773 (BR38_TS6_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012774 (BR38_TS6_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012775 (BR38_TS7_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012776 (BR38_TS7_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012777 (BR38_TS7_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012778 (BR38_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012779 (BR38_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012780 (BR38_TS7_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012781 (BR38_TS8_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012782 (BR38_TS8_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012783 (BR38_TS8_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012784 (BR38_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012785 (BR38_TS8_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012786 (BR38_TS8_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012787 (BR38_TS9_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-012788 (BR38_TS9_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-012789 (BR38_TS9_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012791 (BR38_TS10_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-012792 (BR38_TS10_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-012793 (BR38_TS10_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012794 (BR38_TS10_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012795 (BR38_TS11_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-012796 (BR38_TS11_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-012797 (BR38_TS11_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012798 (BR38_TS11_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012799 (BR38_TS12_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-012800 (BR38_TS12_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-012801 (BR38_TS12_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012802 (BR38_TS12_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-012621** (BR38_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012621.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012621.json>))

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
      "AccountNumber": "798174792283182205156619",
      "CardDiscretionaryBlockData": "242221613736998951113267986434253300885675426532919",
      "EncryptedPINBlockData": "3DFC399944EC0E35A7FE64BEB9B67D933A6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126211",
      "ApprovalNumber": "NG9MI1",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-012621.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012621.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-012717 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-012795, TC-012796, TC-012797, TC-012798</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-012715 (step 2), TC-012716 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-012695, TC-012696, TC-012698, TC-012699, TC-012700, TC-012702, TC-012703, TC-012707, TC-012708, TC-012709, TC-012710, TC-012712, TC-012713, TC-012713 (step 2), TC-012714, TC-012714 (step 2), TC-012715, TC-012716, TC-012717, TC-012718, TC-012718 (step 2), TC-012718 (step 3), TC-012719, TC-012719 (step 2), TC-012720, TC-012720 (step 2), TC-012720 (step 3), TC-012720 (step 4), TC-012721, TC-012721 (step 2), TC-012722, TC-012722 (step 2), TC-012723, TC-012725, TC-012726, TC-012728, TC-012775, TC-012776, TC-012777, TC-012777 (step 2), TC-012778, TC-012778 (step 2), TC-012779, TC-012780</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-012645 (step 2), TC-012683 (step 2), TC-012751 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-012787, TC-012788, TC-012789, TC-012791, TC-012792, TC-012793, TC-012794, TC-012799, TC-012800, TC-012801, TC-012802</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-012643 (step 2), TC-012644 (step 2), TC-012681 (step 2), TC-012682 (step 2), TC-012749 (step 2), TC-012750 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-012621, TC-012622, TC-012624, TC-012625, TC-012626, TC-012628, TC-012629, TC-012633, TC-012634, TC-012635, TC-012636, TC-012637, TC-012639, TC-012640, TC-012641, TC-012641 (step 2), TC-012642, TC-012642 (step 2), TC-012643, TC-012644, TC-012645, TC-012646, TC-012646 (step 2), TC-012646 (step 3), TC-012647, TC-012647 (step 2), TC-012648, TC-012648 (step 2), TC-012648 (step 3), TC-012648 (step 4), TC-012649, TC-012649 (step 2), TC-012650, TC-012650 (step 2), TC-012651, TC-012654, TC-012656, TC-012657, TC-012658, TC-012659, TC-012660, TC-012661, TC-012662, TC-012663, TC-012665, TC-012666, TC-012667, TC-012669, TC-012670, TC-012674, TC-012675, TC-012676, TC-012677, TC-012679, TC-012679 (step 2), TC-012680, TC-012680 (step 2), TC-012681, TC-012682, TC-012683, TC-012684, TC-012684 (step 2), TC-012684 (step 3), TC-012685, TC-012685 (step 2), TC-012686, TC-012686 (step 2), TC-012686 (step 3), TC-012686 (step 4), TC-012687, TC-012687 (step 2), TC-012688, TC-012688 (step 2), TC-012689, TC-012691, TC-012692, TC-012694, TC-012729, TC-012730, TC-012732, TC-012733, TC-012734, TC-012736, TC-012737, TC-012741, TC-012742, TC-012743, TC-012744, TC-012746, TC-012747, TC-012747 (step 2), TC-012748, TC-012748 (step 2), TC-012749, TC-012750, TC-012751, TC-012752, TC-012752 (step 2), TC-012752 (step 3), TC-012753, TC-012753 (step 2), TC-012754, TC-012754 (step 2), TC-012754 (step 3), TC-012754 (step 4), TC-012755, TC-012755 (step 2), TC-012756, TC-012756 (step 2), TC-012757, TC-012759, TC-012760, TC-012762, TC-012763, TC-012764, TC-012765, TC-012765 (step 2), TC-012766, TC-012766 (step 2), TC-012767, TC-012769, TC-012770, TC-012771, TC-012771 (step 2), TC-012772, TC-012772 (step 2), TC-012773, TC-012774, TC-012781, TC-012782, TC-012783, TC-012783 (step 2), TC-012784, TC-012784 (step 2), TC-012785, TC-012786</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-012621**<br>**Test case IDs:** TC-012621..TC-012622, TC-012624..TC-012626, TC-012628..TC-012629, TC-012633..TC-012637, TC-012639..TC-012651, TC-012654, TC-012656..TC-012657, TC-012662..TC-012663, TC-012665..TC-012667, TC-012669..TC-012670, TC-012674..TC-012677, TC-012679..TC-012689, TC-012691..TC-012692, TC-012694..TC-012696, TC-012698..TC-012700, TC-012702..TC-012703, TC-012707..TC-012710, TC-012712..TC-012723, TC-012725..TC-012726, TC-012728..TC-012730, TC-012732..TC-012734, TC-012736..TC-012737, TC-012741..TC-012744, TC-012746..TC-012757, TC-012759..TC-012760, TC-012762<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-012621** (BR38_TS1_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-012622 (BR38_TS1_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-012624 (BR38_TS1_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-012625 (BR38_TS1_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-012626 (BR38_TS1_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-012628 (BR38_TS1_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012629 (BR38_TS1_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-012633 (BR38_TS1_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-012634 (BR38_TS1_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-012635 (BR38_TS1_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-012636 (BR38_TS1_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-012637 (BR38_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-012639 (BR38_TS1_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-012640 (BR38_TS1_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-012641 (BR38_TS1_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012642 (BR38_TS1_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-012643 (BR38_TS1_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012644 (BR38_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-012645 (BR38_TS1_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-012646 (BR38_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-012647 (BR38_TS1_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-012648 (BR38_TS1_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-012649 (BR38_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012650 (BR38_TS1_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012651 (BR38_TS1_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012654 (BR38_TS1_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012656 (BR38_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012657 (BR38_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012662 (BR38_TS2_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012663 (BR38_TS2_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012665 (BR38_TS2_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012666 (BR38_TS2_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012667 (BR38_TS2_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012669 (BR38_TS2_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012670 (BR38_TS2_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012674 (BR38_TS2_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012675 (BR38_TS2_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012676 (BR38_TS2_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012677 (BR38_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012679 (BR38_TS2_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012680 (BR38_TS2_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012681 (BR38_TS2_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012682 (BR38_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012683 (BR38_TS2_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012684 (BR38_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012685 (BR38_TS2_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012686 (BR38_TS2_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012687 (BR38_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012688 (BR38_TS2_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012689 (BR38_TS2_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012691 (BR38_TS2_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012692 (BR38_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012694 (BR38_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012695 (BR38_TS3_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012696 (BR38_TS3_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012698 (BR38_TS3_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012699 (BR38_TS3_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012700 (BR38_TS3_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012702 (BR38_TS3_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012703 (BR38_TS3_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012707 (BR38_TS3_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012708 (BR38_TS3_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012709 (BR38_TS3_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012710 (BR38_TS3_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012712 (BR38_TS3_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-012713 (BR38_TS3_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012714 (BR38_TS3_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012715 (BR38_TS3_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012716 (BR38_TS3_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012717 (BR38_TS3_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012718 (BR38_TS3_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012719 (BR38_TS3_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012720 (BR38_TS3_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012721 (BR38_TS3_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012722 (BR38_TS3_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012723 (BR38_TS3_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012725 (BR38_TS3_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012726 (BR38_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012728 (BR38_TS3_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012729 (BR38_TS4_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012730 (BR38_TS4_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012732 (BR38_TS4_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012733 (BR38_TS4_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012734 (BR38_TS4_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012736 (BR38_TS4_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012737 (BR38_TS4_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012741 (BR38_TS4_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012742 (BR38_TS4_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012743 (BR38_TS4_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012744 (BR38_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012746 (BR38_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-012747 (BR38_TS4_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012748 (BR38_TS4_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012749 (BR38_TS4_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012750 (BR38_TS4_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012751 (BR38_TS4_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012752 (BR38_TS4_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012753 (BR38_TS4_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012754 (BR38_TS4_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012755 (BR38_TS4_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012756 (BR38_TS4_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012757 (BR38_TS4_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012759 (BR38_TS4_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012760 (BR38_TS4_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012762 (BR38_TS4_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-012621** (BR38_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012621.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012621.json>))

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
      "AccountNumber": "798174792283182205156619",
      "CardDiscretionaryBlockData": "242221613736998951113267986434253300885675426532919",
      "EncryptedPINBlockData": "3DFC399944EC0E35A7FE64BEB9B67D933A6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126211",
      "ApprovalNumber": "NG9MI1",  // ❌ ACTUAL "NG9MI1" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `NG9MI1` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-012621.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012621.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0WRI88</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012644</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2D0GOR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012647</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2EQAB2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012646 (step 3)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3EPDM4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012685</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3I7N15</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012687</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3J2IXR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012718 (step 3)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4EUAWM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012748</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4G0OVM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012750</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4ZBZUP</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-012695, TC-012696, TC-012698, TC-012699, TC-012700, TC-012702, TC-012703, TC-012707, TC-012708, TC-012709, TC-012710, TC-012712, TC-012725, TC-012726, TC-012728</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5X0JO2</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-012662, TC-012663, TC-012665, TC-012666, TC-012667, TC-012669, TC-012670, TC-012674, TC-012675, TC-012676, TC-012677, TC-012691, TC-012692, TC-012694</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6IBIVD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012756</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6MRIRP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012688</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9JUJMY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012749</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9P4HLB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012720</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AD4X44</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012689</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AI5Y8G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012757</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ARDCQ3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012752 (step 3)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BHH85X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012679</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BQ9J50</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012643</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CF4P68</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012751</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CG0UN6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012754</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DCWLV1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012642</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DD5MQH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012681</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E12JP8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012715</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EPXBKV</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-012729, TC-012730, TC-012732, TC-012733, TC-012734, TC-012736, TC-012737, TC-012741, TC-012742, TC-012743, TC-012744, TC-012746, TC-012759, TC-012760, TC-012762</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F1IFV8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012683</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J3ZD12</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012646</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JB0M4Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012717</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JS9BV3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012755</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K1TLUZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012718</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KCRLWB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012651</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LQZW31</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012680</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LXKKSF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012645</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MICOQ3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012686</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MXO8X4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012721</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NDJCZY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012722</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NG9MI1</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-012621, TC-012622, TC-012624, TC-012625, TC-012626, TC-012628, TC-012629, TC-012633, TC-012634, TC-012635, TC-012636, TC-012637, TC-012639, TC-012640, TC-012654, TC-012656, TC-012657</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PR5SNU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012650</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q9LSN5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012716</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S47BIL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012747</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SLYD95</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012719</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UDFH55</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012648</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UWSSCN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012714</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VJU9XS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012682</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WSBE6S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012641</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XJ01YJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012684</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YIENAT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012684 (step 3)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YSCS4L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012713</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZMY9GQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012649</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZNAR8Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012723</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZQD6JG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012752</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZRZ3PB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-012753</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-012621**<br>**Test case IDs:** TC-012621..TC-012622, TC-012624..TC-012626, TC-012628..TC-012629, TC-012633..TC-012637, TC-012639..TC-012651, TC-012654, TC-012656..TC-012663, TC-012665..TC-012667, TC-012669..TC-012670, TC-012674..TC-012677, TC-012679..TC-012689, TC-012691..TC-012692, TC-012694, TC-012763..TC-012767, TC-012769..TC-012774, TC-012787..TC-012789, TC-012791..TC-012794<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-012621** (BR38_TS1_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-012622 (BR38_TS1_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-012624 (BR38_TS1_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-012625 (BR38_TS1_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-012626 (BR38_TS1_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-012628 (BR38_TS1_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012629 (BR38_TS1_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-012633 (BR38_TS1_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-012634 (BR38_TS1_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-012635 (BR38_TS1_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-012636 (BR38_TS1_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-012637 (BR38_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-012639 (BR38_TS1_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-012640 (BR38_TS1_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-012641 (BR38_TS1_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012642 (BR38_TS1_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-012643 (BR38_TS1_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012644 (BR38_TS1_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-012645 (BR38_TS1_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-012646 (BR38_TS1_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-012647 (BR38_TS1_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-012648 (BR38_TS1_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-012649 (BR38_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012650 (BR38_TS1_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012651 (BR38_TS1_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012654 (BR38_TS1_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012656 (BR38_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012657 (BR38_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012658 (BR38_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012659 (BR38_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012660 (BR38_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-012661 (BR38_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-012662 (BR38_TS2_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-012663 (BR38_TS2_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012665 (BR38_TS2_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-012666 (BR38_TS2_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-012667 (BR38_TS2_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-012669 (BR38_TS2_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012670 (BR38_TS2_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-012674 (BR38_TS2_TC8) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-012675 (BR38_TS2_TC9) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-012676 (BR38_TS2_TC10) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-012677 (BR38_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012679 (BR38_TS2_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012680 (BR38_TS2_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-012681 (BR38_TS2_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012682 (BR38_TS2_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-012683 (BR38_TS2_TC16) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-012684 (BR38_TS2_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-012685 (BR38_TS2_TC18) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-012686 (BR38_TS2_TC19) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-012687 (BR38_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012688 (BR38_TS2_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012689 (BR38_TS2_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012691 (BR38_TS2_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012692 (BR38_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012694 (BR38_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012763 (BR38_TS5_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-012764 (BR38_TS5_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-012765 (BR38_TS5_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012766 (BR38_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012767 (BR38_TS5_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012769 (BR38_TS6_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012770 (BR38_TS6_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012771 (BR38_TS6_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012772 (BR38_TS6_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012773 (BR38_TS6_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012774 (BR38_TS6_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012787 (BR38_TS9_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-012788 (BR38_TS9_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-012789 (BR38_TS9_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012791 (BR38_TS10_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-012792 (BR38_TS10_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-012793 (BR38_TS10_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012794 (BR38_TS10_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-012621** (BR38_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012621.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012621.json>))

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
      "AccountNumber": "798174792283182205156619",
      "CardDiscretionaryBlockData": "242221613736998951113267986434253300885675426532919",  // ❌ ACTUAL "242221613736998951113267986434253300885675426532919" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "3DFC399944EC0E35A7FE64BEB9B67D933A6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126211",
      "ApprovalNumber": "NG9MI1",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `242221613736998951113267986434253300885675426532919` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-012621.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012621.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>010458676792841598994177893540651676561805728117072</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012663</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>023489907995269683194868139291844732836982791346562</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-012662, TC-012665, TC-012666, TC-012667, TC-012669, TC-012670, TC-012674, TC-012675, TC-012676, TC-012691, TC-012692, TC-012694</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>027825062409795141841224276191093385722101117630453</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012684, TC-012684 (step 2), TC-012684 (step 3)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>070747162211398483291448464216399779089057518922664</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012641, TC-012641 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>081643608277124417197888436101285116069030899946452</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012773</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>134377972014638717111162877685327594893115978534995</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012769, TC-012774</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>134768650465045888652440771262966331206120401585099</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012683</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>168326906207057822253278499498446893160553377167620</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012622</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>179235290876093335571582490961221502985902872138191</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012770</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>180855072242070797955494946790413065794611359995340</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012683 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>197768600968433981610569087685267279532355683307699</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012787</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>200329199498422246842561462237229530999546149664342</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012657</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>215255267711836460569229171011571476419538744658588</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012763</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>238647502051891312349823414971390021196868179630757</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012792</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>242221613736998951113267986434253300885675426532919</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-012621, TC-012624, TC-012625, TC-012626, TC-012628, TC-012629, TC-012633, TC-012634, TC-012635, TC-012636, TC-012639, TC-012640, TC-012654, TC-012656</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>253886481706928243274283355050756133574852628491989</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012677</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>255447908029292423371184042851556801735376951761522</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012642, TC-012642 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>282567053220088820963641732601459793050803488962447</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012685, TC-012685 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>310512069845262900926398506510821672015056360248076</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012651</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>353142657944061053380698762480229146000388488404133</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012688, TC-012688 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>365996675001905780190866490995007016300664929566571</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012689</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>379896346421300692316078537186415982647449459110205</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012793</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>397180909132414514773551807004182366942450432832066</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012681, TC-012681 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>400113761073265014498925617770357124914049725217011</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012661</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>415910650497524535963499656975312326330391007519360</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012789</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>500641204193971172635761367490740063408569584718633</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012764</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>523257807576409356374019254043089492425902256458677</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-012648, TC-012648 (step 2), TC-012648 (step 3), TC-012648 (step 4)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>536241898763482796917149754622487663003543672525068</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012637</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>540838323649078612918054446894738126385861095772060</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012766, TC-012766 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>554605083447958474907346967293800498727109146783492</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-012646, TC-012646 (step 2), TC-012646 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>588077023290568761211167897128248014706369989888225</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012771, TC-012771 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>600036406463122672295941086768357782894429764078345</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012687, TC-012687 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>628163974637562081059044335115960432325519640333905</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012644, TC-012644 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>652820625770508656455373292697750143083561757365016</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012649, TC-012649 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>654990162430900001894155798323083522087670517435203</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012660</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>687563525950007911107731392702096055442472203464777</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012682, TC-012682 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>706101538351827494318168397080937347182318882325446</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-012686, TC-012686 (step 2), TC-012686 (step 3), TC-012686 (step 4)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>709741928808953066904314921074798413890711972279920</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012772, TC-012772 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>713227410636703574768633607808504442207387591823896</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012658</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>739913932347109844562936969569750499097094350782994</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012659</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>799781254654398203615402106144913238349984050274639</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012643, TC-012643 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>829312195897889036933625579976725529203687372727391</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012645</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>847893211648799957050682321857151941333968391881056</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012791, TC-012794</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>851563118313177009914188790447060000981669456074732</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012650, TC-012650 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>857230381609641227503779475331464269502216327335249</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012767</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>872725444159769771111737319476122646130575552876818</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012645 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>876165361678135358731891089196872338861712268601264</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012680, TC-012680 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>941869831380390022407259056867754464046055667068874</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012765, TC-012765 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>953210309762583565037916347010950545737886747756991</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-012788</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>954262093569426026664643354875035538897625488927739</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012647, TC-012647 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>974748483693627218181387627740750605356680614792145</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-012679, TC-012679 (step 2)</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-012649**<br>**Test case IDs:** TC-012649..TC-012651, TC-012687..TC-012689, TC-012721..TC-012723, TC-012755..TC-012757, TC-012766..TC-012767, TC-012772..TC-012773, TC-012778..TC-012779, TC-012784..TC-012785, TC-012789, TC-012793, TC-012797, TC-012801<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-012649** (BR38_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012650 (BR38_TS1_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012651 (BR38_TS1_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-012687 (BR38_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012688 (BR38_TS2_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012689 (BR38_TS2_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012721 (BR38_TS3_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012722 (BR38_TS3_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012723 (BR38_TS3_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012755 (BR38_TS4_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012756 (BR38_TS4_TC22) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012757 (BR38_TS4_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012766 (BR38_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012767 (BR38_TS5_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012772 (BR38_TS6_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012773 (BR38_TS6_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012778 (BR38_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012779 (BR38_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012784 (BR38_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012785 (BR38_TS8_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012789 (BR38_TS9_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012793 (BR38_TS10_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012797 (BR38_TS11_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012801 (BR38_TS12_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-012649** (BR38_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012649.step1.purchase.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012649.step1.purchase.json>))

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
      "AccountNumber": "953745449822837645188623",
      "CardDiscretionaryBlockData": "652820625770508656455373292697750143083561757365016",
      "EncryptedPINBlockData": "7484334C63C2DEAB85DC0B90DE6CABB397EB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126491",
      "ApprovalNumber": "ZMY9GQ",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-012649.step2.reversal.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012649.step2.reversal.json>))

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
      "AccountNumber": "953745449822837645188623",
      "CardDiscretionaryBlockData": "652820625770508656455373292697750143083561757365016",
      "EncryptedPINBlockData": "DE2DC50219C96153865E76D2D6F390F5C4A0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126491",
      "ApprovalNumber": "KVHVO2",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-012649.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012649.step3.totals.json>))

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
      "HardwareVersion": "ZBH6B4C8",
      "SoftwareVersion": "OZZWYN7I",
      "FirmwareVersion": "809FO2S6",
      "SequenceNumber": "126492",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-012649.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012649.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-012649 (step 3), TC-012650 (step 3), TC-012651 (step 2), TC-012687 (step 3), TC-012688 (step 3), TC-012689 (step 2), TC-012721 (step 3), TC-012722 (step 3), TC-012723 (step 2), TC-012755 (step 3), TC-012756 (step 3), TC-012757 (step 2), TC-012766 (step 3), TC-012767 (step 2), TC-012772 (step 3), TC-012773 (step 2), TC-012778 (step 3), TC-012779 (step 2), TC-012784 (step 3), TC-012785 (step 2), TC-012789 (step 2), TC-012793 (step 2), TC-012797 (step 2), TC-012801 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-012637**<br>**Test case IDs:** TC-012637, TC-012677, TC-012710, TC-012744<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-012637** (BR38_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-012677 (BR38_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012710 (BR38_TS3_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012744 (BR38_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-012637** (BR38_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012637.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>))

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
      "AccountNumber": "186154522033537522242326",
      "CardDiscretionaryBlockData": "536241898763482796917149754622487663003543672525068",
      "EncryptedPINBlockData": "34A50E478F85252AF1AB5524FB09FE5B8F91",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126371",
      "ApprovalNumber": "NG9MI1",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "7897581274",
      "WICDiscountAmount": "0000000000000000000000000000000052648945",  // ❌ ACTUAL "0000000000000000000000000000000052648945" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000052648945` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-012637.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000050241056</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-012677</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000052648945</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-012637</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000057272355</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-012744</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000094811302</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-012710</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-012637**<br>**Test case IDs:** TC-012637, TC-012677, TC-012710, TC-012744<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-012637** (BR38_TS1_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-012677 (BR38_TS2_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012710 (BR38_TS3_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-012744 (BR38_TS4_TC11) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-012637** (BR38_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012637.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>))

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
      "AccountNumber": "186154522033537522242326",
      "CardDiscretionaryBlockData": "536241898763482796917149754622487663003543672525068",
      "EncryptedPINBlockData": "34A50E478F85252AF1AB5524FB09FE5B8F91",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126371",
      "ApprovalNumber": "NG9MI1",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "7897581274",
      "WICDiscountAmount": "0000000000000000000000000000000052648945",
      "WICProductData": "JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX",  // ❌ ACTUAL "JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'JUOI'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-012637.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>3WC911A2D9OJA2PX8U5B9RQ2M36LAPIEB9DQD1IQ7XF1WSLVOCTIF43I1RRFUZ13NSDRTHWKBAW7QVCD6FWVUJL2HWSQ18BXW1W9HU5YZEX33646VGLX41B3RF7S9AA09BX2DZLEN2ZPFZ9PNUA8A57HR7IUPSPSOFD24JMDFF31IB4DQMXF8WDMHOYI2I65XX7ATEZFQ8HYAGKK89V9TTLWGJVU0OBHZL0KO53S6SDLI61XZE3CT4KTVZVXGXPUMKZQUEDP1S8W1YCKAIBILHOHN88GRICXMG75QVA5RTYZBI2UELUOQ0BVKQHMJXIKGN197RE4HFDJT6GR7DO0ST7HMYCIO7DT9TNHZ8DGJAL97XLOJ5DKRNLFLPU7HNIJIZUORRXJ6TTE78ZR8JCWW20XQOEN961SNOOPRW8KNRTSEV5C295FM9NL7E4JOOXD62ZNFFTY8QO1E3BC8U0JZE93230APPV763XBEGFZ4GDHM2LTMURNJITN6XSFWESIJDT3IHG2RDD04EGLXXF522AG7IUQSEYXG4V3NWDU5QFOOQ4U67O1L0IZRBXP42MPA7LNGQVTDOVV3N2KFFMGR16SWFC0GYI3YWUN2X05ROEF3PATFQLHN5041ZL766OLPJDRIMZAZH47RENVPSWRVO6R1O9MRZVRQ9M6I4BB25RJHA6JHXUPG3PCC7X9LQE74QIY5D45BZ25WDIH9NQWAUY2P5MTG51SAOCEZ29WPQLGAR3C1JOTBNMY2ZAW05G5W56SYXJFQDVGJE2PY2UE2PQE3RWYH805U0NBHM1XLSEAUXLVEHOSVI6DI4LA6SSI52WOGNENSKQVYW8BJ43HBD54J2SFJ6ENGVM8TGMC9HVEYQZT8VC4ZPASAQEEA5BFH75229BHO0F7B81UOOC9L874QOQI77Q3B9UBIMI8BMLK8BHVMT0TFJ57BYW9HYQ4KQ8RWZHGIV66ZO8DADYVES2XD4O8MEEECWNVQPV2J5S6TZLFDKYOU615OJX3ASFXW3ZZZ921JA7IPJKDSAZQ4BDJZYKNLHZJBQ5WA4KPVS0UBN4085IC0HJ7M4PG3ZHY4SE35DX2N1WWKNF0XJ2VRHUY71Q4AHCEI4YRONWL3R4282HQ6QESM1OHKUJEOQ7W7EWE66J7HIEA4WGH6ACYUZ0HRI7B2DNI9IRBCBRUQORHAT5WFD1IUISV4W6R0P8HADEWS6LITTYEN3VTQWP0W0CPHP5N6YHGOSPFI9LWKJIG47TJ9DW3F6BJO2Y5DXBF9W994YI2TOUZHT1M6ECQ5S675UYC7EV159CMAWA727XDNI85622QMMJK844EOCXVJWE70BJUXXV6FDK82HG3NA7LHQL8BRUSITRAI3KODXCGAW6ACKO6EPD0TXWWZBS37VT65KG2GK6HH5VI2GBT7A6W5PND293IR0S51HMEA8BVY3S8CKNHF5WYXCQC9VV8OAM1GR9RET2RU9CUGRHQXLNGFNH2H35OK0860R41APV60N954NWRXJAP2A3YAEFUTX2GS39CWE64E6RAPYGDJSH9YK9UDVFGX9QOBX8B75WFI8TWFPHIRA9CCEYJUK1QYC38A2ZMEU0A6G2GLS0X34O16QUER00AQAYNOCE9OS9MP87U2JVH4IIOFPKRX4CNY3GSG9KL0I19Z5NGVJQZ5UWQD55HJWZ2QB09632QNAJTTJD25G9MEYE3SILQ1Q9XL8XON1RSM57SGBXY9EMER7XUE322ZYZMPFYSSDVPCT8D71YGKI0J98H2Y1ACF6C90PQOH36PZA0GSTIB482QHBV0FTJDWP0V887ZF0HVSXEFX5YADGSCH8G70PWHNUTEH43MJ8MCMXIBAROI6N2QY27HLC12BRF0G5KFJKQYGHHWOH0APPSQRM2S3PRY9Y9BT3U42U3VLJ3SG7KIZMZL513NVRU3KZKU7GOBGJIU0YCAIW94RQNAFBHO54TQSM6J28CRXMKMELTF5AECRI97GSCQOF437DFJ35IZWI3I0R95QGKYK2Y5CVEUE47U494VQWFD0FE20B3DV9YU7Q1MP4HG98RVR4LK9DCH9ADLU14H4P2P1LS01ZOOHYZOCIBG4XUWB6EDSBZM9OT6JVCELZLO2GMG8V1FYX9A840UX1EO887EMB6E9UQKJD8A7GSE4E59TC0MWENAJ58PBXMOLCUQGHF255U168JC9V28IB64F9ZO8853UJ11GCYPNWD550R87S5XA2F4JFV4BEY76HTJG1WAHX4B71STXZMMZ4ZDLNDP4SVIU332C8PMCDNRRDBAQ3XZC27XJAU8XAH4OPKR5LMD7S5MQTORZ9YUXWZ12VJKHHDQ5PD5SY163QWFFH72X7QE57NWFOY9F5FXBCJP6HD92D7WH0ZVP9TDQKW5ZCFVT1RU3BOD37XOYPFUGORL9XEJ9TCWHDMTP3AC8YJKVMRR1I5IZR1FGFLNGIL1OJIMPNKZGYM8CCMUTBSSDG4XRTKGIY5R7CNX8S1P6927P5UXSYL45QPY9AXT8CB87TLGWZKD8SPJIG3DT2WFWQ5SX8GI35SD9TCJ33AINEI93DPCWTS7B4CROQCSR6F7HIBZ1X97ZHC1SE4QUC8W1001S7OMOQLBQ326NMIOUT4KUE4IL5YUH608FVC5X76O21O47LY8LH07QKE54RK4AOJK0HX6Y2C2F759TIIAL9R7SCMP5C3AM1OB2BWBWQB101O9Y13N2YZ0WS1M53BD9RIBD4BDKAXD7QV212CQBRHER9LTUS3KHKT2XHQ6D7XKRVSSLG04CKB5M8EXCB40IZL9D149Q3MHBY02L2UW8NA9C0ATBHPOP17KB6E3IFD00SKGKOHZC1OOYTPUAF99CIQI62LFK3AIK9VKC1BRAZWVJ9ND5TWEVPG1GLY783J8AER938NPJTSVIBXJX1L3WR5KYK9MA2RNL1FLBYLK82COLCXDU3QHNS9G44MOS1F00ZOIV01SENAAJ</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-012710</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-012637</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>S6PC9RWNQ7TWSJREVV13O6X2HUN9U3URCBL3AMNR3GPTSXQGD7ZWYVVQ1BE0ZS07INGUJFTCBMWEY11OZ6XLPZN8NRIK7LGOMWDSXWUPLH62VRI8XBQYRUELYZJBN54337YNI5KD2VW0DIL2IVRED54RFTZH6GCS2RYOL6CCF4X5HDQA7MH4SQKXNQLKEQBRT5MMA9GZ7BDTJ79NRFZ0OYQK06J9YXJ2H3UI9L72Q2XOSHBGOCFDLZD0QQHYDIP2QGGKXQHRBZKOSKRHL7ZNZ55XGCX52ZKR0XO6JE2PTWZR1D7XRLY984D5T9DJ26L7Y1D2B52M95KSAIARC6ZC4Z8NU7LM9V1DT7COFM2X213VAIOASA40VNVIP7G6F73TDJG7N5AT8D51QRWOR0G1I5NV40OIM6J8PUN4ARABGR5REGZWFM2T9TKS875RK2O0AWISNE5FOM5NDRRCPP335S7OMY5MOK02S6CVQ9YAW4J67ZLRYST7CR292DULEB674V1MFEM61NCUIN7S7O6KP0467OJW1EWCTYICL20V6RN97OJBZO9YXWPIX7QA2E3X18GO8813IKEQIQ9CAYW8NIHZ36UO7SVNICBBJLXSB75M3PNBRIPG3WO6JYWJ3TNAXQDP5H2K4AS1IGKF9HVGDBID0OTFYC0IIONK0OPBI2DBXSRCUS3857LLA9BCQTLCFEI8Y6EK6DCC5QOYJVPZQEA5I98KHYMEGUYJCWBNJCY737WIP7R81EMCVLQ9WVKRO2ZQA118T2QCMPB4WT29OYPLAMDPRKUY6W1R6H3AGAYQW3FVXO1YNDGEZP9I859Y8W3CYZOOF9QRN7U950KZMN2Z4P4Q34ZDN6GY08P4246S3EHS7MB74VXFXJ6TVQMTW8C15K41BAA55NH125Z07HBRUJWNXOBAA8A67TPS3HC45YDGFJ61ZB3XLFDQC9L6U8KK9ZSF8TDUHS354A6W1Q8SM638JRTX7BGW9JBV6N93TTNDL3IOT3PP441H3DPFLMEBXIDP3YTXKAXG00S9F9P4RDMYFKCH1PNVZXU4N89SDL11H0G9TZOW7DD9BYCUZTAXAC831946JCPE7HUU2XJS1V4W4JG28Y1ULSEUWWJFQ3WLYR2XG5F4YX2NIHZFV85DLI5UHI1X72VA9O8D3N5I8B4T19U5Z3GGXWPDEN0C5VSMZPBC50NRM52RQOZU5F98ABRQYFBSNEOALH4RGR8VKXQN4I8ULMYA6A7DSO09ODD7K9M5GV526QY8KTKPCIFEFCK7LQLLDF2L3R5RRLA7K20AXMSAQ5AC4QYJQ55S0S5V7RRX8I5OILZKTDIUDOX3MHA90KX55II8D7G0TKOOGEM0PP82Y0D7MTN80T4ARWW74KTPQBCFEXQSN9FYO2BOJXL8HIV2AIDTILB7SNOOF442CAVQPI4W89FFWCGIVPTSW3Z3PD0U3SEJH9BCQAOBXRD6SRJIU6CKMRR8Q9YAGUQ14IDCM3DXPAJQ3AMGO6JVV3747BV85M70DU2QQFWBQ7SV4UXVL8XAW0DOE9IQI3YY6SVXO1KSPGF335ZGH1R699YMYFJCI9TCDJGCAVSVA6TPJCFZKNPE3MUA2NA3PWAH75I642SKQRVHI0EN7B1BHOQZESORO1ZZ7VQ19JWMIXY8A4OCQKIZOZ1YOKR9933SLTTTII2ETJIQCLIZSAK1GAQC1BX7QHTYI6NACA5643NJDPC6R3KBJ4SSP1KE9QCC2ZK17ZJ6XQVBBZS0NRXWZ4BSRTORQRCQ5B2UHO9KMBP1N8D5YCEJPIM7URENGS07QLPDJT6CRT1XABUZBC7PZC36LU49J4ASVJ9CP38SR0O996ZFNDJQWMCIY44OEWEIC75LHR5MUZ7RER6AWLTS0SC7O1ZQWXTDFEJJXS74ABYBII0XB5SXD3YYF1QPNY6BCV1E4D2M0RPAHCXOP023BBIDAQHT15MRF4Z5MGTYTNU9AYA4EFFVUX8KTQMSJL7V70455JY7D2IDOF3GF0LYG4W88UTOB87JZ5SHLV60SMDGPOCJ9LZ44R338T7SRZPS6RZUJ6S9KZONQR24BVLBVQ0TFFFTJ1Q08PID6CZY5U0LPM02FON5Z5FZLN7UX4IQ6BD3G15FSV27EJW0NM6Q5OCZ3ERZKRCFW1OHH04AGMSZHWJKQE6W73MKCM973N1N8ZB2V50AA0FNB5BCYENQKGTNF2VGH5LCB82ZW641CNWXC37B2E3B7VN37TW5KX9STGPUA89RG735RC8YKF8OY6HI4JWGUWMUY03HQTHIJSD0TKH9RWJK8ABRYV80O082C0S9P4N2HG8X6V5D2KB7QBGT2F6ITLPC7MOMB17P91HQOBXENC4DE93UF033QIAPFYKIC7I37OLVUVWAKB6RZO9A1EXOS92K3EUJ6RVKM65BHCIE48IFXE88ZIKM00AJXD0RXXM2I0KZHEHOKNPX59DC0ITKD08PZH4G4PBOOLPIMQLBF3P7WA8ENHA8EPAQH9WF9HG523X05DMLIXCXBOEMH9L1HPE1CJGONDBQ4EI9ICZJS0BA4M5DS4SVGOBQ5FZM75GC2QXDUAYYT3QZZ9KQUL4HW6ULDSMB6CPS5CP239ZNAL7NXYAPP534EPFMX9FHPXRKP55FG7JC1369LW8PA6BGPAOFRFLN7EJP5P3S93JJX0DPBQCSJ9ZK30Z8PBXM2KAIAH2NPRJWM20CXND390346HC5S0WJMJJEW0NVX9KUN1EIFFDOQUNFOCYWAXUGCVLQWAIKP5SHTT47KVMCA3KNWRRM3SJC054OBBD0TNGRICGWSU1K7TS4ESX62YZPN916XL09VCTXF8MDCOQRT1BAQX7TP1Y6OIZCBGB06LDQ24EHOD4MDQWUFMG9UNNR7OQIGK54XHKP4KVE467TNNJN2MDBFUFI2RLYS09V5FHC4CGJ3VV2E75REMDKUD9MXDFFYGWYHCN6NH2RXEW8KEJK9</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-012677</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>V7TYXGKCC7DDETJBIB12KR1Y8MUJLUAYVPB9SP5QZKJHS6OHRLYS2A6D9W1EZ0OD6862F2AL9RL5MN6TS38JGPP6ZKE8L0LC3YWKICCO4CFWET4QMFR73YWKW897YME2GAFOFSMIUBNX9B4UQK5HQSOTVEHZO3GFLTVFIFDS71Q7G5NB2CBBM4KZD3XFFAPH0VH4DEOJIJPRFTNQODY1M0USRDGPTEIIGWP88AHBSPEC77A2CW62WEYEQPCAP6N7AH7L5ASGWANR3LE5GCD65X3ML2AONJ75E1VKQ6US44D7T5ROFFQAPCMBHNLTXRVKH6U2DFVHRIVR2N03SDEGTBNJMUESHBR2936CQZNFLNHRFSZYJX4RPOL3QLYJM035N65ZB2Z7U6J59G8FR8MA64X4IHQ2QIAKVL8T2WCEZ7ZGZUM03VUI8783A0KQZTCPDFFM1AEN7HJB45XEHRIAGID4GNHB8F70RN3BS4U0NCPFEJ65LK0RABW23IFL9H22WIO71UXG3AJUDS6W70G8C48W8FXHPCTUSAAPBONSXV7XFMHFHUWAT6NMT8ZY97ENM1WEW0ZIT5A5QVQG1KP1U31QR7NLBL8MBK6OGC6KGUUPTNSUFK30JD36J0XLOOUGGYOKNYY4YRNUNAATD95HWZL3Y1KV20N0B3Q237MLRJTD1Y7I2JNI8OD3R0WTJOO82KBTALXTQMYACVSNDUBZDSS0WBLLF117CN8XOA9X8GT9OHU5VKV572BZRGGI6NB6SU0ZOW3NPAM4EP3Z386Z8A4CHT6634H5D1NULZM0H786PN6VRKYUNNT514BEAUBCB0ERKSE7BB8F3TZPCH5FN4Y61DIOYGUIDOJ3PGTOBIRNGHADDCPRO69OM2Q2UFWTSSXVULHKZQRSLPACSJUV9ZIZ11DYQ7LUDN64UEHWVJZUZD2GORTE3KB4R28JXPN62PPNTF103FZDG11VIVASHLYLU9Z882OS11H8W3BYWXQC6A496SR63JVXHB8HVBHPAIKZTV8T3LQFNZHH6U2Y7POHPKCMYT4OGCBVK4GTWCDWYKTFO3SH3PCYBLED15L0F45NYM8M8H9R05Z6GGSVQXJL8CJV26ZMVJYN1C9EWR1U9PSHEY2A5GSKIF586NUMEHAQPW1B7D6FJQ21J7G9U8D0FSGBRK76WC084EKT6YEY5OFZ410PVF6OECILAC5U8QBRRSRXPUNSTKWXF7IH9NZXBD8MZGT0CV7VKW1CROL88VK4840E1CJFQ42ACLAA5OTT67UZBYOQ5HFV8JT7XKSBM64028WEMJ8KHILPM3MVGC11CN0T25L0DGC5MCC4AFGKWC2AZWU4USJGFUA30WVYQC9IZ0IT9ZJ3FC16IQ93TBD1499RVYUZGTMKGAEL2ZMADUWMU1ESFLA6H5URHFUSMUR8MAVL0FOXWQHEQMZWSNV3CBOG2F7B35GKWRPZXEIYNY11RCJFC0BNBTGPOZ3DDNVKL5OHJEFW5ZNP4WIETHXYWAYCZ2ONCQTSANEVO3K8AUZYANXN5JZ35MBMHA3R4IU7C09C78GC8BT4JUXPA9V3KWYIS0N6N2EZ3AW6PGC7F9BP2S6V4OHMD25DU1NAZNKKOCZ4HCZACTIQJDZ2IXBWF6YJO9ISJQG92UF7KZ12T2W17CGO8A8DJQWZ33AI0RWHD8OGF6UQPTITJ9KZQUYBIPYRNUDNUY2F8SZYP906SKHAE2E346PV0QUO2R05A0RYY5R9DZHRW0AUN5YMPA36WOZXXXRNILPKE7QXYI2PZYOI1SR6DSUQMKB03IIW1W6OPUENXFTV2BC3SG6XPE8KLYMRUA51YM2SSC81SBHCBUQ591V2XV0QN0AGWCTDEGYDTD2GJGB97KSOL14RSB8AMANSQ2PIP0B2KR37AQVZ60K2JBWW43SZBVYH30DIHSWMFBVISII858RELGI2M5ZCEBBPC6FCXNJ5NJHU23U6W54CEZGVMA4ZBOP0V4HANOYRGORVYKR6J8MCFC5I6JIUSNEM6Z1LHX8NNZY7GXOEZBLRJKHV4GJRF7XFMSU53MY2WHT8RRA5UKANWAKBCK8T35GXF9CN2C85WH2F7B1V0BOXN1F93T6JJSZE5P3FGTXRAHHNU9LNHX2RDZ94H6Y754AE71D867OG542YMB23FR09ZG417122GPK5BUZPTC4KFA4G24UJX6VELL3E6II66Z72N15K3WCT391KX99LA0FDVOZ0HYJBPUNC7V131GVARXS5SJJ5KU3UN7UGKP4CN9RCX7BXBMTYUKNXNNK9NK269TQH77USD1HBX48NMYBHC5C222W3NOMYV3KOGKJAO5FQJHE9TLZ7RJKEU1ABSO6IU4WCFZB9SVYRCILNKM5J6EFFG90WQCRUUFJ4L6XJ8LUZEFHH0O8ZJLE8BVTG2MP01J8HPERUW00WM6SDGE4OXFHYC3UBY88MG98018DP2PC2MJJBQ0PJWP1HKB3EFXUQ5DKQ13O6V1LUD9VJB173PYXHWLGW48WY6LI8ZW0F1U0UU945SRVPM48AVJ1WBFI01YGTJB4OCETXNAKTL996Q579DC8CP23UPXFKXZ3Z9S1RWKO548JE4A90BMJ197EVTHKE5TVEX7JXBOOCOK1QRHDUOB23JGGS2AODJSXRYBWT1G5KQOJYB6NIT5SDTC648MJ29CAXJJF0C5GNQ8UY0NOKAR6EVJJ031MC7AKBBJC2IWJKCFUZC1EHOG5BDP3H4VNZPCT8H06YXN8V7MEK18AT1N1CRF2KIM1AYVY1UFYFBHNX3E7C4HBQ41IV2ARCRK8FV0D0I43LBKCOWO4ASD42DYJABUZ3J4EE2N3869QP438APOUOTKXFVWHJEBB2CTGSNNDQE7JCNCHE7H6V69D5AY6PHCEP6VSJ1FCR5WL1UO2602MFIU7KG7Z8WEL1K0UXRZHOKIQWWGDDS9PFBJ5T6889CKX6ORH34QPAR9C9DJ8GR</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-012744</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-012656**<br>**Test case IDs:** TC-012656, TC-012694, TC-012728, TC-012762<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-012656** (BR38_TS1_TC27) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-012694 (BR38_TS2_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012728 (BR38_TS3_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-012762 (BR38_TS4_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-012656** (BR38_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012656.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012656.json>))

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
      "AccountNumber": "798174792283182205156619",
      "CardDiscretionaryBlockData": "242221613736998951113267986434253300885675426532919",
      "EncryptedPINBlockData": "3DFC399944EC0E35A7FE64BEB9B67D933A6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126561",
      "ApprovalNumber": "NG9MI1",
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
          "VariableInformation": "2975"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-012656.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012656.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-012656, TC-012694, TC-012728, TC-012762</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-012746**<br>**Test case IDs:** TC-012746<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-012746** (BR38_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-012746** (BR38_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012746.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012746.json>))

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
      "AccountNumber": "170866992547194178951191",
      "CardDiscretionaryBlockData": "222145638755283971403511822718659945636147149518141",
      "EncryptedPINBlockData": "D1194D2EB1BCBB64C2145CA095EEBAB4B9FC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "127461",
      "ApprovalNumber": "EPXBKV",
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
      "TokenPANSuffix": "1465",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-012746.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012746.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-012746</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-012657**<br>**Test case IDs:** TC-012657..TC-012661<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-012657** (BR38_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012658 (BR38_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012659 (BR38_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012660 (BR38_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-012661 (BR38_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-012657** (BR38_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-012657.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012657.json>))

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
      "AccountNumber": "060566338037172534388449",
      "CardDiscretionaryBlockData": "200329199498422246842561462237229530999546149664342",
      "EncryptedPINBlockData": "95B972863FCF61627793AB435913FA5FFD4D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126571",
      "ApprovalNumber": "NG9MI1",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-012658</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-012657</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-012661</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-012659</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-012660</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-012763**<br>**Test case IDs:** TC-012641, TC-012643, TC-012649, TC-012657..TC-012661, TC-012679, TC-012681, TC-012687, TC-012713, TC-012715, TC-012721, TC-012747, TC-012749, TC-012755, TC-012763..TC-012767, TC-012769..TC-012789, TC-012791..TC-012802<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-012641 (BR38_TS1_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-012643 (BR38_TS1_TC17) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-012649 (BR38_TS1_TC23) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-012657 (BR38_TS1_TC28) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-012658 (BR38_TS1_TC29) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012659 (BR38_TS1_TC30) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-012660 (BR38_TS1_TC31) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-012661 (BR38_TS1_TC32) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-012679 (BR38_TS2_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012681 (BR38_TS2_TC14) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012687 (BR38_TS2_TC20) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012713 (BR38_TS3_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012715 (BR38_TS3_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012721 (BR38_TS3_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012747 (BR38_TS4_TC13) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-012749 (BR38_TS4_TC15) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-012755 (BR38_TS4_TC21) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-012763** (BR38_TS5_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-012764 (BR38_TS5_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-012765 (BR38_TS5_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012766 (BR38_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012767 (BR38_TS5_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012769 (BR38_TS6_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012770 (BR38_TS6_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012771 (BR38_TS6_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012772 (BR38_TS6_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012773 (BR38_TS6_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012774 (BR38_TS6_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012775 (BR38_TS7_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012776 (BR38_TS7_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012777 (BR38_TS7_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012778 (BR38_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012779 (BR38_TS7_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012780 (BR38_TS7_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012781 (BR38_TS8_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-012782 (BR38_TS8_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-012783 (BR38_TS8_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012784 (BR38_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012785 (BR38_TS8_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012786 (BR38_TS8_TC7) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-012787 (BR38_TS9_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-012788 (BR38_TS9_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-012789 (BR38_TS9_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-012791 (BR38_TS10_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-012792 (BR38_TS10_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-012793 (BR38_TS10_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012794 (BR38_TS10_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012795 (BR38_TS11_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-012796 (BR38_TS11_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-012797 (BR38_TS11_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012798 (BR38_TS11_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-012799 (BR38_TS12_TC1) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-012800 (BR38_TS12_TC2) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-012801 (BR38_TS12_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012802 (BR38_TS12_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-012763** (BR38_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-012763.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012763.json>))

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
      "AccountNumber": "966871181275192509395386",
      "CardDiscretionaryBlockData": "215255267711836460569229171011571476419538744658588",
      "EncryptedPINBlockData": "5563EDD6FDFCBB8539E4F3B4EF61306C4744",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "127631",
      "ApprovalNumber": "HCJQ94",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-012763.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012763.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-012641 (step 2), TC-012643 (step 2), TC-012649 (step 2), TC-012657, TC-012658, TC-012659, TC-012660, TC-012661, TC-012679 (step 2), TC-012681 (step 2), TC-012687 (step 2), TC-012713 (step 2), TC-012715 (step 2), TC-012721 (step 2), TC-012747 (step 2), TC-012749 (step 2), TC-012755 (step 2), TC-012763, TC-012764, TC-012765, TC-012765 (step 2), TC-012766, TC-012766 (step 2), TC-012767, TC-012769, TC-012770, TC-012771, TC-012771 (step 2), TC-012772, TC-012772 (step 2), TC-012773, TC-012774, TC-012775, TC-012776, TC-012777, TC-012777 (step 2), TC-012778, TC-012778 (step 2), TC-012779, TC-012780, TC-012781, TC-012782, TC-012783, TC-012783 (step 2), TC-012784, TC-012784 (step 2), TC-012785, TC-012786, TC-012787, TC-012788, TC-012789, TC-012791, TC-012792, TC-012793, TC-012794, TC-012795, TC-012796, TC-012797, TC-012798, TC-012799, TC-012800, TC-012801, TC-012802</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-012628**<br>**Test case IDs:** TC-012628, TC-012669, TC-012702, TC-012736<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-012628** (BR38_TS1_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-012669 (BR38_TS2_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012702 (BR38_TS3_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-012736 (BR38_TS4_TC6) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-012628** (BR38_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012628.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012628.json>))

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
      "AccountNumber": "798174792283182205156619",
      "CardDiscretionaryBlockData": "242221613736998951113267986434253300885675426532919",
      "EncryptedPINBlockData": "3DFC399944EC0E35A7FE64BEB9B67D933A6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126281",
      "ApprovalNumber": "NG9MI1",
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
          "VariableInformation": "90747281"  // ❌ ACTUAL "90747281" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `90747281` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '90747281' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-012628.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012628.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>06276047</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-012669</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>16443662</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-012736</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>29007758</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-012702</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>90747281</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-012628</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-012654**<br>**Test case IDs:** TC-012654, TC-012692, TC-012726, TC-012760<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-012654** (BR38_TS1_TC26) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-012692 (BR38_TS2_TC24) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012726 (BR38_TS3_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-012760 (BR38_TS4_TC25) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-012654** (BR38_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012654.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012654.json>))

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
      "AccountNumber": "798174792283182205156619",
      "CardDiscretionaryBlockData": "242221613736998951113267986434253300885675426532919",
      "EncryptedPINBlockData": "3DFC399944EC0E35A7FE64BEB9B67D933A6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126541",
      "ApprovalNumber": "NG9MI1",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-012654.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012654.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-012654, TC-012692, TC-012726, TC-012760</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-012746**<br>**Test case IDs:** TC-012746<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-012746** (BR38_TS4_TC12) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-012746** (BR38_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012746.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012746.json>))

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
      "AccountNumber": "170866992547194178951191",
      "CardDiscretionaryBlockData": "222145638755283971403511822718659945636147149518141",
      "EncryptedPINBlockData": "D1194D2EB1BCBB64C2145CA095EEBAB4B9FC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "127461",
      "ApprovalNumber": "EPXBKV",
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
      "TokenPANSuffix": "1465",  // ❌ ACTUAL "1465" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `1465` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-012746.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012746.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>1465</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-012746</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-012765**<br>**Test case IDs:** TC-012765..TC-012766, TC-012771..TC-012772, TC-012777..TC-012778, TC-012783..TC-012784<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-012765** (BR38_TS5_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-012766 (BR38_TS5_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-012771 (BR38_TS6_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012772 (BR38_TS6_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012777 (BR38_TS7_TC3) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012778 (BR38_TS7_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-012783 (BR38_TS8_TC4) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-012784 (BR38_TS8_TC5) - BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-012765** (BR38_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-012765.step1.return.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012765.step1.return.json>))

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
      "AccountNumber": "901501449007870579747889",
      "CardDiscretionaryBlockData": "941869831380390022407259056867754464046055667068874",
      "EncryptedPINBlockData": "F3070A90497D158D41F009D45D43EF5EB59C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "127651",
      "ApprovalNumber": "F1XBI5",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-012765.step2.void-return.json](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012765.step2.void-return.json>))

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
      "AccountNumber": "901501449007870579747889",
      "CardDiscretionaryBlockData": "941869831380390022407259056867754464046055667068874",
      "EncryptedPINBlockData": "3E7C3B3848BFFF202D1049A7444E4E302D29",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "127651",
      "ApprovalNumber": "CZ6PMF",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-012765 (step 2), TC-012766 (step 2), TC-012771 (step 2), TC-012772 (step 2), TC-012777 (step 2), TC-012778 (step 2), TC-012783 (step 2), TC-012784 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011320Z` · 2026-12-13 01:13 UTC
