# Full-run-11_Dec - a_toda_hora_global_ebt (BR70 BUYPASS ATL105 A Toda Hora Global EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/a_toda_hora_global_ebt](<../../../Full-run-11_Dec/a_toda_hora_global_ebt>) - BR `a_toda_hora_global_ebt` (BR70 BUYPASS ATL105 A Toda Hora Global EBT, build `full-atl105-42e84be46d`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-019595**<br>**Test case IDs:** TC-019595..TC-019596, TC-019598..TC-019600, TC-019602..TC-019603, TC-019607..TC-019611, TC-019613..TC-019625, TC-019628, TC-019630..TC-019637, TC-019639..TC-019641, TC-019643..TC-019644, TC-019648..TC-019651, TC-019653..TC-019663, TC-019665..TC-019666, TC-019668..TC-019670, TC-019672..TC-019674, TC-019676..TC-019677, TC-019681..TC-019684, TC-019686..TC-019697, TC-019699..TC-019700, TC-019702..TC-019704, TC-019706..TC-019708, TC-019710..TC-019711, TC-019715..TC-019718, TC-019720..TC-019731, TC-019733..TC-019734, TC-019736..TC-019741, TC-019743..TC-019763, TC-019765..TC-019776<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-019595** (BR70_TS1_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019596 (BR70_TS1_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019598 (BR70_TS1_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019599 (BR70_TS1_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019600 (BR70_TS1_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019602 (BR70_TS1_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019603 (BR70_TS1_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019607 (BR70_TS1_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019608 (BR70_TS1_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019609 (BR70_TS1_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019610 (BR70_TS1_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019611 (BR70_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019613 (BR70_TS1_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019614 (BR70_TS1_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019615 (BR70_TS1_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019616 (BR70_TS1_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019617 (BR70_TS1_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019618 (BR70_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019619 (BR70_TS1_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019620 (BR70_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019621 (BR70_TS1_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019622 (BR70_TS1_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019623 (BR70_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019624 (BR70_TS1_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019625 (BR70_TS1_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019628 (BR70_TS1_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019630 (BR70_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019631 (BR70_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019632 (BR70_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019633 (BR70_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019634 (BR70_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019635 (BR70_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019636 (BR70_TS2_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019637 (BR70_TS2_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019639 (BR70_TS2_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019640 (BR70_TS2_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019641 (BR70_TS2_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019643 (BR70_TS2_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019644 (BR70_TS2_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019648 (BR70_TS2_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019649 (BR70_TS2_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019650 (BR70_TS2_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019651 (BR70_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019653 (BR70_TS2_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019654 (BR70_TS2_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019655 (BR70_TS2_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019656 (BR70_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019657 (BR70_TS2_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019658 (BR70_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019659 (BR70_TS2_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019660 (BR70_TS2_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019661 (BR70_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019662 (BR70_TS2_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019663 (BR70_TS2_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019665 (BR70_TS2_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019666 (BR70_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019668 (BR70_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019669 (BR70_TS3_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019670 (BR70_TS3_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019672 (BR70_TS3_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019673 (BR70_TS3_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019674 (BR70_TS3_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019676 (BR70_TS3_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019677 (BR70_TS3_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019681 (BR70_TS3_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019682 (BR70_TS3_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019683 (BR70_TS3_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019684 (BR70_TS3_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019686 (BR70_TS3_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019687 (BR70_TS3_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019688 (BR70_TS3_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019689 (BR70_TS3_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019690 (BR70_TS3_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019691 (BR70_TS3_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019692 (BR70_TS3_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019693 (BR70_TS3_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019694 (BR70_TS3_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019695 (BR70_TS3_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019696 (BR70_TS3_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019697 (BR70_TS3_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019699 (BR70_TS3_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019700 (BR70_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019702 (BR70_TS3_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019703 (BR70_TS4_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019704 (BR70_TS4_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019706 (BR70_TS4_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019707 (BR70_TS4_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019708 (BR70_TS4_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019710 (BR70_TS4_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019711 (BR70_TS4_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019715 (BR70_TS4_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019716 (BR70_TS4_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019717 (BR70_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019718 (BR70_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019720 (BR70_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019721 (BR70_TS4_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019722 (BR70_TS4_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019723 (BR70_TS4_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019724 (BR70_TS4_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019725 (BR70_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019726 (BR70_TS4_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019727 (BR70_TS4_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019728 (BR70_TS4_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019729 (BR70_TS4_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019730 (BR70_TS4_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019731 (BR70_TS4_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019733 (BR70_TS4_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019734 (BR70_TS4_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019736 (BR70_TS4_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019737 (BR70_TS5_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019738 (BR70_TS5_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019739 (BR70_TS5_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019740 (BR70_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019741 (BR70_TS5_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019743 (BR70_TS6_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019744 (BR70_TS6_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019745 (BR70_TS6_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019746 (BR70_TS6_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019747 (BR70_TS6_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019748 (BR70_TS6_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019749 (BR70_TS7_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019750 (BR70_TS7_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019751 (BR70_TS7_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019752 (BR70_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019753 (BR70_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019754 (BR70_TS7_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019755 (BR70_TS8_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019756 (BR70_TS8_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019757 (BR70_TS8_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019758 (BR70_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019759 (BR70_TS8_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019760 (BR70_TS8_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019761 (BR70_TS9_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019762 (BR70_TS9_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019763 (BR70_TS9_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019765 (BR70_TS10_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019766 (BR70_TS10_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019767 (BR70_TS10_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019768 (BR70_TS10_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019769 (BR70_TS11_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019770 (BR70_TS11_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019771 (BR70_TS11_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019772 (BR70_TS11_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019773 (BR70_TS12_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019774 (BR70_TS12_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019775 (BR70_TS12_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019776 (BR70_TS12_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-019595** (BR70_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019595.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019595.json>))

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
      "AccountNumber": "477580463312595453583570",
      "CardDiscretionaryBlockData": "417509081397221988551829864832983596868478577260501",
      "EncryptedPINBlockData": "605A7C679C23C41515988E0282D1EA85F1E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "195951",
      "ApprovalNumber": "SD01M7",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-019595.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019595.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-019691 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-019769, TC-019770, TC-019771, TC-019772</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-019689 (step 2), TC-019690 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-019669, TC-019670, TC-019672, TC-019673, TC-019674, TC-019676, TC-019677, TC-019681, TC-019682, TC-019683, TC-019684, TC-019686, TC-019687, TC-019687 (step 2), TC-019688, TC-019688 (step 2), TC-019689, TC-019690, TC-019691, TC-019692, TC-019692 (step 2), TC-019692 (step 3), TC-019693, TC-019693 (step 2), TC-019694, TC-019694 (step 2), TC-019694 (step 3), TC-019694 (step 4), TC-019695, TC-019695 (step 2), TC-019696, TC-019696 (step 2), TC-019697, TC-019699, TC-019700, TC-019702, TC-019749, TC-019750, TC-019751, TC-019751 (step 2), TC-019752, TC-019752 (step 2), TC-019753, TC-019754</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-019619 (step 2), TC-019657 (step 2), TC-019725 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-019761, TC-019762, TC-019763, TC-019765, TC-019766, TC-019767, TC-019768, TC-019773, TC-019774, TC-019775, TC-019776</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-019617 (step 2), TC-019618 (step 2), TC-019655 (step 2), TC-019656 (step 2), TC-019723 (step 2), TC-019724 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-019595, TC-019596, TC-019598, TC-019599, TC-019600, TC-019602, TC-019603, TC-019607, TC-019608, TC-019609, TC-019610, TC-019611, TC-019613, TC-019614, TC-019615, TC-019615 (step 2), TC-019616, TC-019616 (step 2), TC-019617, TC-019618, TC-019619, TC-019620, TC-019620 (step 2), TC-019620 (step 3), TC-019621, TC-019621 (step 2), TC-019622, TC-019622 (step 2), TC-019622 (step 3), TC-019622 (step 4), TC-019623, TC-019623 (step 2), TC-019624, TC-019624 (step 2), TC-019625, TC-019628, TC-019630, TC-019631, TC-019632, TC-019633, TC-019634, TC-019635, TC-019636, TC-019637, TC-019639, TC-019640, TC-019641, TC-019643, TC-019644, TC-019648, TC-019649, TC-019650, TC-019651, TC-019653, TC-019653 (step 2), TC-019654, TC-019654 (step 2), TC-019655, TC-019656, TC-019657, TC-019658, TC-019658 (step 2), TC-019658 (step 3), TC-019659, TC-019659 (step 2), TC-019660, TC-019660 (step 2), TC-019660 (step 3), TC-019660 (step 4), TC-019661, TC-019661 (step 2), TC-019662, TC-019662 (step 2), TC-019663, TC-019665, TC-019666, TC-019668, TC-019703, TC-019704, TC-019706, TC-019707, TC-019708, TC-019710, TC-019711, TC-019715, TC-019716, TC-019717, TC-019718, TC-019720, TC-019721, TC-019721 (step 2), TC-019722, TC-019722 (step 2), TC-019723, TC-019724, TC-019725, TC-019726, TC-019726 (step 2), TC-019726 (step 3), TC-019727, TC-019727 (step 2), TC-019728, TC-019728 (step 2), TC-019728 (step 3), TC-019728 (step 4), TC-019729, TC-019729 (step 2), TC-019730, TC-019730 (step 2), TC-019731, TC-019733, TC-019734, TC-019736, TC-019737, TC-019738, TC-019739, TC-019739 (step 2), TC-019740, TC-019740 (step 2), TC-019741, TC-019743, TC-019744, TC-019745, TC-019745 (step 2), TC-019746, TC-019746 (step 2), TC-019747, TC-019748, TC-019755, TC-019756, TC-019757, TC-019757 (step 2), TC-019758, TC-019758 (step 2), TC-019759, TC-019760</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-019595**<br>**Test case IDs:** TC-019595..TC-019596, TC-019598..TC-019600, TC-019602..TC-019603, TC-019607..TC-019611, TC-019613..TC-019625, TC-019628, TC-019630..TC-019631, TC-019636..TC-019637, TC-019639..TC-019641, TC-019643..TC-019644, TC-019648..TC-019651, TC-019653..TC-019663, TC-019665..TC-019666, TC-019668..TC-019670, TC-019672..TC-019674, TC-019676..TC-019677, TC-019681..TC-019684, TC-019686..TC-019697, TC-019699..TC-019700, TC-019702..TC-019704, TC-019706..TC-019708, TC-019710..TC-019711, TC-019715..TC-019718, TC-019720..TC-019731, TC-019733..TC-019734, TC-019736<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-019595** (BR70_TS1_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019596 (BR70_TS1_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019598 (BR70_TS1_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019599 (BR70_TS1_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019600 (BR70_TS1_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019602 (BR70_TS1_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019603 (BR70_TS1_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019607 (BR70_TS1_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019608 (BR70_TS1_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019609 (BR70_TS1_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019610 (BR70_TS1_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019611 (BR70_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019613 (BR70_TS1_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019614 (BR70_TS1_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019615 (BR70_TS1_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019616 (BR70_TS1_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019617 (BR70_TS1_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019618 (BR70_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019619 (BR70_TS1_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019620 (BR70_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019621 (BR70_TS1_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019622 (BR70_TS1_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019623 (BR70_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019624 (BR70_TS1_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019625 (BR70_TS1_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019628 (BR70_TS1_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019630 (BR70_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019631 (BR70_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019636 (BR70_TS2_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019637 (BR70_TS2_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019639 (BR70_TS2_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019640 (BR70_TS2_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019641 (BR70_TS2_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019643 (BR70_TS2_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019644 (BR70_TS2_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019648 (BR70_TS2_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019649 (BR70_TS2_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019650 (BR70_TS2_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019651 (BR70_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019653 (BR70_TS2_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019654 (BR70_TS2_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019655 (BR70_TS2_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019656 (BR70_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019657 (BR70_TS2_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019658 (BR70_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019659 (BR70_TS2_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019660 (BR70_TS2_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019661 (BR70_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019662 (BR70_TS2_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019663 (BR70_TS2_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019665 (BR70_TS2_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019666 (BR70_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019668 (BR70_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019669 (BR70_TS3_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019670 (BR70_TS3_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019672 (BR70_TS3_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019673 (BR70_TS3_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019674 (BR70_TS3_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019676 (BR70_TS3_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019677 (BR70_TS3_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019681 (BR70_TS3_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019682 (BR70_TS3_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019683 (BR70_TS3_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019684 (BR70_TS3_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019686 (BR70_TS3_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019687 (BR70_TS3_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019688 (BR70_TS3_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019689 (BR70_TS3_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019690 (BR70_TS3_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019691 (BR70_TS3_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019692 (BR70_TS3_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019693 (BR70_TS3_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019694 (BR70_TS3_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019695 (BR70_TS3_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019696 (BR70_TS3_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019697 (BR70_TS3_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019699 (BR70_TS3_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019700 (BR70_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019702 (BR70_TS3_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019703 (BR70_TS4_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019704 (BR70_TS4_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019706 (BR70_TS4_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019707 (BR70_TS4_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019708 (BR70_TS4_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019710 (BR70_TS4_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019711 (BR70_TS4_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019715 (BR70_TS4_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019716 (BR70_TS4_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019717 (BR70_TS4_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019718 (BR70_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019720 (BR70_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019721 (BR70_TS4_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019722 (BR70_TS4_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019723 (BR70_TS4_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019724 (BR70_TS4_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019725 (BR70_TS4_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019726 (BR70_TS4_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019727 (BR70_TS4_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019728 (BR70_TS4_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019729 (BR70_TS4_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019730 (BR70_TS4_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019731 (BR70_TS4_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019733 (BR70_TS4_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019734 (BR70_TS4_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019736 (BR70_TS4_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019595** (BR70_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019595.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019595.json>))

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
      "AccountNumber": "477580463312595453583570",
      "CardDiscretionaryBlockData": "417509081397221988551829864832983596868478577260501",
      "EncryptedPINBlockData": "605A7C679C23C41515988E0282D1EA85F1E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "195951",
      "ApprovalNumber": "SD01M7",  // ❌ ACTUAL "SD01M7" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `SD01M7` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-019595.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019595.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>062POJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019731</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0RU4MU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019697</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1MPHRQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019619</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>31UKEJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019721</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>39G1MJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019726 (step 3)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3FDHTJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019694</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3WN85P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019695</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4E688V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019658 (step 3)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4O61PM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019620</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6MRE89</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019696</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>76NTIG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019725</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7QFNXU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019687</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7Y5PO4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019617</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8QAJ5T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019689</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>914PVG</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-019636, TC-019637, TC-019639, TC-019640, TC-019641, TC-019643, TC-019644, TC-019648, TC-019649, TC-019650, TC-019651, TC-019665, TC-019666, TC-019668</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9NR65Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019692</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9P7D8F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019692 (step 3)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AUGS9G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019618</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AUWRMU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019621</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C57O8V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019659</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CFJVCN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019722</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CH5U9U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019623</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CKNZAZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019620 (step 3)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EWWY0B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019663</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EYOHGB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019724</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G1Z06O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019729</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GEPAKH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019693</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GT3ERJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019728</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H780DR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019655</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HLSO6V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019688</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HYSLY1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019658</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I57LP5</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019703, TC-019704, TC-019706, TC-019707, TC-019708, TC-019710, TC-019711, TC-019715, TC-019716, TC-019717, TC-019718, TC-019720, TC-019733, TC-019734, TC-019736</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IMDEV0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019625</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>INSBKS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019624</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IP81W4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019615</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KP1LZR</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019669, TC-019670, TC-019672, TC-019673, TC-019674, TC-019676, TC-019677, TC-019681, TC-019682, TC-019683, TC-019684, TC-019686, TC-019699, TC-019700, TC-019702</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M4Q4OE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019661</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NCQUGY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019662</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NJREU2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019657</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OESLA4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019727</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OZ1BM8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019653</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QSIR63</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019690</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R8WNV9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019730</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RG1HVN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019654</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RM5LM1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019656</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SD01M7</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-019595, TC-019596, TC-019598, TC-019599, TC-019600, TC-019602, TC-019603, TC-019607, TC-019608, TC-019609, TC-019610, TC-019611, TC-019613, TC-019614, TC-019628, TC-019630, TC-019631</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T6E64X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019660</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UWI0F2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019616</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VPQK2L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019691</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XH13J7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019723</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XLO5MW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019726</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZDLFHM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019622</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-019595**<br>**Test case IDs:** TC-019595..TC-019596, TC-019598..TC-019600, TC-019602..TC-019603, TC-019607..TC-019611, TC-019613..TC-019625, TC-019628, TC-019630..TC-019637, TC-019639..TC-019641, TC-019643..TC-019644, TC-019648..TC-019651, TC-019653..TC-019663, TC-019665..TC-019666, TC-019668, TC-019737..TC-019741, TC-019743..TC-019748, TC-019761..TC-019763, TC-019765..TC-019768<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-019595** (BR70_TS1_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019596 (BR70_TS1_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019598 (BR70_TS1_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019599 (BR70_TS1_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019600 (BR70_TS1_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019602 (BR70_TS1_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019603 (BR70_TS1_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019607 (BR70_TS1_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019608 (BR70_TS1_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019609 (BR70_TS1_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019610 (BR70_TS1_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019611 (BR70_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019613 (BR70_TS1_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019614 (BR70_TS1_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019615 (BR70_TS1_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019616 (BR70_TS1_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019617 (BR70_TS1_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019618 (BR70_TS1_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019619 (BR70_TS1_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019620 (BR70_TS1_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019621 (BR70_TS1_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019622 (BR70_TS1_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019623 (BR70_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019624 (BR70_TS1_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019625 (BR70_TS1_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019628 (BR70_TS1_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019630 (BR70_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019631 (BR70_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019632 (BR70_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019633 (BR70_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019634 (BR70_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019635 (BR70_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019636 (BR70_TS2_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019637 (BR70_TS2_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019639 (BR70_TS2_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019640 (BR70_TS2_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019641 (BR70_TS2_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019643 (BR70_TS2_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019644 (BR70_TS2_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019648 (BR70_TS2_TC8) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019649 (BR70_TS2_TC9) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019650 (BR70_TS2_TC10) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019651 (BR70_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019653 (BR70_TS2_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019654 (BR70_TS2_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019655 (BR70_TS2_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019656 (BR70_TS2_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019657 (BR70_TS2_TC16) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019658 (BR70_TS2_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019659 (BR70_TS2_TC18) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019660 (BR70_TS2_TC19) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019661 (BR70_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019662 (BR70_TS2_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019663 (BR70_TS2_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019665 (BR70_TS2_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019666 (BR70_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019668 (BR70_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019737 (BR70_TS5_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019738 (BR70_TS5_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019739 (BR70_TS5_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019740 (BR70_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019741 (BR70_TS5_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019743 (BR70_TS6_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019744 (BR70_TS6_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019745 (BR70_TS6_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019746 (BR70_TS6_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019747 (BR70_TS6_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019748 (BR70_TS6_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019761 (BR70_TS9_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019762 (BR70_TS9_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019763 (BR70_TS9_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019765 (BR70_TS10_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019766 (BR70_TS10_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019767 (BR70_TS10_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019768 (BR70_TS10_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-019595** (BR70_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019595.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019595.json>))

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
      "AccountNumber": "477580463312595453583570",
      "CardDiscretionaryBlockData": "417509081397221988551829864832983596868478577260501",  // ❌ ACTUAL "417509081397221988551829864832983596868478577260501" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "605A7C679C23C41515988E0282D1EA85F1E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "195951",
      "ApprovalNumber": "SD01M7",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `417509081397221988551829864832983596868478577260501` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-019595.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019595.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>004221002487447724976053452073179256909400414398886</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019596</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>013797605412389707353388438777422501633736019680223</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019615, TC-019615 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>018386008526820517439706708125720386679409509311505</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019662, TC-019662 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>024914724699204091714558660593505348162517822907019</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019620, TC-019620 (step 2), TC-019620 (step 3)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>039892800903387939058237042866091792213514284708677</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019741</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>079836665101417895596364046129094021882882952824742</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019765, TC-019768</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>098530680907838886151440653650216257814216722810986</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019625</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>164744541964094731740578749310550174214612320110627</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019747</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>166168495819029081931244637858647968216818417772248</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019653, TC-019653 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>168981383620097425503785201999451207357019549738616</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019633</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>196353305176892989339670916879026031013808272834554</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019635</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>203343298319073990128183563640972901701231573786970</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019740, TC-019740 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>204390571336165269517768617525936705836747955933602</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019655, TC-019655 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>306278026816775898381256342478547790400798777506800</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019621, TC-019621 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>323224762208196963952184296962126655370689653903900</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019660, TC-019660 (step 2), TC-019660 (step 3), TC-019660 (step 4)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>323623205525916766484811482649649223539339262129521</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019616, TC-019616 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>351407977493997277939531213649582272122765382241497</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019743, TC-019748</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>387597221259182566458991611187389684583053467202887</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019637</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>411075360740655271720851079592608870114647196965550</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019658, TC-019658 (step 2), TC-019658 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>412521730006946205100683754640360348125680806669129</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019611</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>417509081397221988551829864832983596868478577260501</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-019595, TC-019598, TC-019599, TC-019600, TC-019602, TC-019603, TC-019607, TC-019608, TC-019609, TC-019610, TC-019613, TC-019614, TC-019628, TC-019630</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>422886553018411658406735694385500850681766151874677</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019739, TC-019739 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>457603202159672122789917090249724018626229674356071</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019624, TC-019624 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>458117180010227236975800990293966491221568135978134</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019762</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>468125332955639907506080999571142380561384452178606</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019657 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>486843075682759972134951460773327321337145284386748</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019659, TC-019659 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>508811428826746282813727907655564496983965788804640</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019746, TC-019746 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>545067214986607582534368587641000051686489202248789</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019619</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>547985999559856002830299164053826325456302572501211</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019663</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>587455646874511580787395487769740170822118600658528</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019744</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>606955821167105902672867336755857503655401616545973</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019657</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>635041937088920117511710012105935407484422865959801</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019622, TC-019622 (step 2), TC-019622 (step 3), TC-019622 (step 4)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>664528167114822126990337184890020611162153490748929</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019766</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>664935841916761273487409108830448335588841919969042</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019745, TC-019745 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>681532310188248175806771321524393292670038403532080</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019619 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>683472963639473431129707574538042732558746261908830</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019654, TC-019654 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>692425813578674680144156093197599475873524664544002</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019737</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>710994675489787032167469957451057648169558977564593</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019617, TC-019617 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>717694347197293460019663226268297710266695102541814</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-019636, TC-019639, TC-019640, TC-019641, TC-019643, TC-019644, TC-019648, TC-019649, TC-019650, TC-019665, TC-019666, TC-019668</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>740001652995824333020398294675012646251452558908859</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019634</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>751554383431779301896077401499007810738639051114981</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019656, TC-019656 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807272994822346581223238938426472606163090296048378</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019738</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>810399889488676468987707159329798932397625727931373</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019651</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>858400582221126424316723673169282388677209740413606</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019763</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>872317721220460633977660169826315018799689984878037</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019623, TC-019623 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>929293411334647792008380584565907187145522939835719</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019632</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>953621055683600630373407441045646652970165831197640</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019618, TC-019618 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>973846786415003689756876282085787201751085242658876</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019761</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>973895537872968171945919639162676046673398964836813</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019767</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>986299024017658925587745201496331476455389715468046</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019661, TC-019661 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>987038881808576283459029974139904427834440728822739</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019631</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-019623**<br>**Test case IDs:** TC-019623..TC-019625, TC-019661..TC-019663, TC-019695..TC-019697, TC-019729..TC-019731, TC-019740..TC-019741, TC-019746..TC-019747, TC-019752..TC-019753, TC-019758..TC-019759, TC-019763, TC-019767, TC-019771, TC-019775<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-019623** (BR70_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019624 (BR70_TS1_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019625 (BR70_TS1_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019661 (BR70_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019662 (BR70_TS2_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019663 (BR70_TS2_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019695 (BR70_TS3_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019696 (BR70_TS3_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019697 (BR70_TS3_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019729 (BR70_TS4_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019730 (BR70_TS4_TC22) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019731 (BR70_TS4_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019740 (BR70_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019741 (BR70_TS5_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019746 (BR70_TS6_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019747 (BR70_TS6_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019752 (BR70_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019753 (BR70_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019758 (BR70_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019759 (BR70_TS8_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019763 (BR70_TS9_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019767 (BR70_TS10_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019771 (BR70_TS11_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019775 (BR70_TS12_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-019623** (BR70_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019623.step1.purchase.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019623.step1.purchase.json>))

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
      "AccountNumber": "148403620922733075643019",
      "CardDiscretionaryBlockData": "872317721220460633977660169826315018799689984878037",
      "EncryptedPINBlockData": "758516ACE952313BA9681D070E5D8C0B163B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196231",
      "ApprovalNumber": "CH5U9U",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-019623.step2.reversal.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019623.step2.reversal.json>))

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
      "AccountNumber": "148403620922733075643019",
      "CardDiscretionaryBlockData": "872317721220460633977660169826315018799689984878037",
      "EncryptedPINBlockData": "22E17B0A671E4FB0AB4F72F02BE4BCAD85E1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196231",
      "ApprovalNumber": "KQV4C0",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-019623.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019623.step3.totals.json>))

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
      "HardwareVersion": "QOW87ZNJ",
      "SoftwareVersion": "4MCBKBBT",
      "FirmwareVersion": "YT3NMVI0",
      "SequenceNumber": "196232",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-019623.step3.totals.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019623.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-019623 (step 3), TC-019624 (step 3), TC-019625 (step 2), TC-019661 (step 3), TC-019662 (step 3), TC-019663 (step 2), TC-019695 (step 3), TC-019696 (step 3), TC-019697 (step 2), TC-019729 (step 3), TC-019730 (step 3), TC-019731 (step 2), TC-019740 (step 3), TC-019741 (step 2), TC-019746 (step 3), TC-019747 (step 2), TC-019752 (step 3), TC-019753 (step 2), TC-019758 (step 3), TC-019759 (step 2), TC-019763 (step 2), TC-019767 (step 2), TC-019771 (step 2), TC-019775 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019611**<br>**Test case IDs:** TC-019611, TC-019651, TC-019684, TC-019718<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019611** (BR70_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019651 (BR70_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019684 (BR70_TS3_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019718 (BR70_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-019611** (BR70_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019611.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019611.json>))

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
      "AccountNumber": "041635467135166926164409",
      "CardDiscretionaryBlockData": "412521730006946205100683754640360348125680806669129",
      "EncryptedPINBlockData": "82676A66EEB7212C2B376AAA52A27E88ABCD",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196111",
      "ApprovalNumber": "SD01M7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "2589094477",
      "WICDiscountAmount": "0000000000000000000000000000000012033382",  // ❌ ACTUAL "0000000000000000000000000000000012033382" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "7L2CB59EJLABVRPDPOI6L5V5GNU5YV52BKKTPRCL35OTSXYPDQD9NMAN47LTF0MVWSR8YUJ15DHTCYRK9XG0HGKR34LTVYR08NNR46RJ8F8UI1F6W4V1Z3LRZYK3EFL4Q8T0FELRYDQ5IAYNN0HZJP294DXGQ8UQ9LWEVDS67211DGV1RE8VSUBCCJ1D44IPD02IKWC23E40CLV9DQQCSVLQ52ZQFQXQDE5A0QPNZ6LAX95D7ASJNEDD6HINHNQCVGCU26G0DF4UBSFVRH08ZNHM73BTOJLN9JSJBE4JBNV1SIOT1WRF6IDJPHM4BEPEV0ZP0EMMV53PZ9PL6H4J988GDBOITSFJH95ALUS4WGBMK0SF1SITFNY5JA95EY27XVAD8E4RLHJ8OU4FZTRCAJNCH7UX3799RA0V1X7GF57FF4POK11R0HR7IISH1M67YPFTHHYPA7E9VK5VIE7JJ2XS28Z3BUXR2KTTLA212NKFJN6HUU09MG3VSOPNCSPIJU7BGJA6KMCZB9ORVSSO3EYTJQ5WAGBXB15NGD1GRU5LD5AOJ282AKBSZ8M2Q5A1E1Q7TPQ5AW5B4G78E7X77EVJWRCX4WRMWLX403GFGU12HI3DURF3EU978K9PRGS7B1KX0Q9TNHSJXAVXKJ3BZ1EK9ZCX1FHTJ3KXNC1RUXP3H2KLWXN7IDZJI2L3RRW0ZKU10MJPF6WMS0GANVZTKZDZ97QFZKES0JXY6NGNMNKI6IXV4GYD5X7LA9B3EVMBEDI7BHCRBLBM0PJ8LXWCNEP84087LYX4OOHC9LGHFM9G9W2NJH3U1GKE05OND9ZKI7ADPK3PN8M89SGFT4LM4DGXZ658XLAOT3W9SWUGR6PG8GM515S3M756RKR6HQ3MH3GV19C893MSQ0Z85RJ6C05K068GDJFZIYMTC1UTBNR3MGJEEU8DOLC0LHIHM6KZG2UQIOAV8QNAVOECH0APCPSMXJTUOL1LXEO83TPXOWVAJ7HNXVMMD6JCKMGXSBMRC9I0L3NFTS2RFM5YLAMKMP68NFOULRGV19O71HUW8AAO4WAESXCMO1VY5RKMHL1519R8OLAHF6KLTB6X88L3MXG08OW1IM4HGFV0SBT1QV7HF41DQZOBR0XRDXAA6Q1ST7XQLH1PINJJB7E5CKB31TTASBP9DJ1BRFKFDTDVYLPONOLU3O33O9BQMD2S4AUZBS5MP2ZVWSSOJY6DG9S4O5RUW6TEWT94611UXF0VE85YP2D2J6OCO9L6WQ8VZ20V81U7DLJV4BWGE27Z69LH3FFT8PB53HB72566SRBVFCG9KHG8E6PW2CBHRHCDRE93RVXJFNZWNIQAVEETZTCHF0VF9NE1AR0WLYESPNOBXG4TYC1HTYFUH6V12JD6RBMVE18VCOQ6H87F00ZPEXQCB2P5S15OKKW1GCOOL77XFLBM1RLCPJ0F2HITIFTVBNAXROW0WANRW7TX7K697W7N4J6EUIDAHE9AHUOUE2GXS71QCXHXNEY4LZDHGZNIBBNLVL3SNLRYTP15DWXFANPUY5UHZGZ9I89JNPKR6YMNJTSNX9JF0UZLQD1PPQR6QHBKK47UXWG67MWD6DARBXRAQB6D0VMXF7S9LO3U9VZXKW8FCAP9G1UVLU1UJHWQVSEYXDO9JKOKPT13XAURBBNSHKS3B1EILJBHBNIEHEGDAJN6KNZW14F9BC4F3RJOIDLR1BQKWL1BINK4AWUXLXGJ29R3AQOZZVRRI7HL00493EIP544F8NZSZVGC1XSGIJ1V1CHZ6GESR2EXIH5F896U1LKTU789TVAIVR57A1Q649YWDNA94L9D55X206HAXT0ARIJWZX3KG7WIOCKL3RR41U9AABE1E75ZOV5I1A4M07ZI8F4HB6H7CMH2KREQO65MIN98WA47MFOM0SIUVHBOK1383UXF6ZGMFKWX9MNJASVEN4Y01L3A31KENYA6KYAA4DJT4JESBL8TL694HOFEQ64O1OXJT5S0QSQ9YIY0R0UPSI1ACDERCZ8N1Z6CLOHG50NQ7208WBRQSG2G8CV2MHCWW1F4DPCKQUEJIFNSYZCIJRBKNUHXE6HGOAFG6EOMT567RXE7U13ETENK9BE8QZK9AQ9YDS5PX0VPKEDC6S5I2GITMK675QPZI7JEHB0O1R1VO26DDVGQBW9HWWO9FAUI1YL2ZX0MGJF38Y8D13JUBQW10ACS0DDS7RYRI5AGPV912DQ8JGRZOKYWDT0HTHB0B5Y6RUX8KF41C4I0SF1K52X5OGUD361ITVOCMATMPBZL7N4LNU7L5IWRQOOFFC20AXJ381B7D22O8JLK576V0YBY153RL0YF7QCIBNZBXY11BUOYJKYR8RBUJCEFDG440K2FQAVQUEY3SSRM1M5GWNXS3MX8P3J8TTBGG1ALCFKHQ79BNIA3XLP1HBHIMTLDQYWGMXMHRY0RU7HKPUTKZ7U2ITKVJ87UK3D1IOMHNJDNSQ051XNXG872LAGGZ1DP9M643ACRPZU2FALBSMI2IZSOM45AAS2NU8FKR45GZ7RXHR45W4LUF99KBJBNKW9QSU3A17AJY74YK8TLCZ0D8O1UIRMGDMF9B8IW2E55U9N47MZPNDET4UY7KRWWM06RCM8V3PC1K0LNKIOI5WGU1KYT961XPBAYH92WC2HJLDMOZV45LVABWGET0FO1ECPKFEP0P0E2WP94L9A3817KMB2UF3PEEFRQYOD22UZNPJQVRV2YK6GAD1QRDY2LGI69VVNO1QQ6ES7PJVE3EVXL3RL3D5BDJCN1BJNYUBDXENVB2ZCJZ8GL99WQ26QQE4331CGVW33F7DZTBVFFFBCABJDPP8SBLWXS9NJTDAKW6ODPFXBM2K6EW6ETKOA4SAQWVO8T890M3LKY2VB7VIVTY1FEGY99C3DS06L9OHKP94YV3PC6CO1VBY506TE3N1UNGR16GWC5DLYS1B962L5B10IQGNL14W9YE",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000012033382` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-019611.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019611.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000012033382</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019611</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000018674389</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019684</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000026452432</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019651</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000058718977</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019718</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019611**<br>**Test case IDs:** TC-019611, TC-019651, TC-019684, TC-019718<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019611** (BR70_TS1_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019651 (BR70_TS2_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019684 (BR70_TS3_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019718 (BR70_TS4_TC11) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-019611** (BR70_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019611.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019611.json>))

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
      "AccountNumber": "041635467135166926164409",
      "CardDiscretionaryBlockData": "412521730006946205100683754640360348125680806669129",
      "EncryptedPINBlockData": "82676A66EEB7212C2B376AAA52A27E88ABCD",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196111",
      "ApprovalNumber": "SD01M7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "2589094477",
      "WICDiscountAmount": "0000000000000000000000000000000012033382",
      "WICProductData": "7L2CB59EJLABVRPDPOI6L5V5GNU5YV52BKKTPRCL35OTSXYPDQD9NMAN47LTF0MVWSR8YUJ15DHTCYRK9XG0HGKR34LTVYR08NNR46RJ8F8UI1F6W4V1Z3LRZYK3EFL4Q8T0FELRYDQ5IAYNN0HZJP294DXGQ8UQ9LWEVDS67211DGV1RE8VSUBCCJ1D44IPD02IKWC23E40CLV9DQQCSVLQ52ZQFQXQDE5A0QPNZ6LAX95D7ASJNEDD6HINHNQCVGCU26G0DF4UBSFVRH08ZNHM73BTOJLN9JSJBE4JBNV1SIOT1WRF6IDJPHM4BEPEV0ZP0EMMV53PZ9PL6H4J988GDBOITSFJH95ALUS4WGBMK0SF1SITFNY5JA95EY27XVAD8E4RLHJ8OU4FZTRCAJNCH7UX3799RA0V1X7GF57FF4POK11R0HR7IISH1M67YPFTHHYPA7E9VK5VIE7JJ2XS28Z3BUXR2KTTLA212NKFJN6HUU09MG3VSOPNCSPIJU7BGJA6KMCZB9ORVSSO3EYTJQ5WAGBXB15NGD1GRU5LD5AOJ282AKBSZ8M2Q5A1E1Q7TPQ5AW5B4G78E7X77EVJWRCX4WRMWLX403GFGU12HI3DURF3EU978K9PRGS7B1KX0Q9TNHSJXAVXKJ3BZ1EK9ZCX1FHTJ3KXNC1RUXP3H2KLWXN7IDZJI2L3RRW0ZKU10MJPF6WMS0GANVZTKZDZ97QFZKES0JXY6NGNMNKI6IXV4GYD5X7LA9B3EVMBEDI7BHCRBLBM0PJ8LXWCNEP84087LYX4OOHC9LGHFM9G9W2NJH3U1GKE05OND9ZKI7ADPK3PN8M89SGFT4LM4DGXZ658XLAOT3W9SWUGR6PG8GM515S3M756RKR6HQ3MH3GV19C893MSQ0Z85RJ6C05K068GDJFZIYMTC1UTBNR3MGJEEU8DOLC0LHIHM6KZG2UQIOAV8QNAVOECH0APCPSMXJTUOL1LXEO83TPXOWVAJ7HNXVMMD6JCKMGXSBMRC9I0L3NFTS2RFM5YLAMKMP68NFOULRGV19O71HUW8AAO4WAESXCMO1VY5RKMHL1519R8OLAHF6KLTB6X88L3MXG08OW1IM4HGFV0SBT1QV7HF41DQZOBR0XRDXAA6Q1ST7XQLH1PINJJB7E5CKB31TTASBP9DJ1BRFKFDTDVYLPONOLU3O33O9BQMD2S4AUZBS5MP2ZVWSSOJY6DG9S4O5RUW6TEWT94611UXF0VE85YP2D2J6OCO9L6WQ8VZ20V81U7DLJV4BWGE27Z69LH3FFT8PB53HB72566SRBVFCG9KHG8E6PW2CBHRHCDRE93RVXJFNZWNIQAVEETZTCHF0VF9NE1AR0WLYESPNOBXG4TYC1HTYFUH6V12JD6RBMVE18VCOQ6H87F00ZPEXQCB2P5S15OKKW1GCOOL77XFLBM1RLCPJ0F2HITIFTVBNAXROW0WANRW7TX7K697W7N4J6EUIDAHE9AHUOUE2GXS71QCXHXNEY4LZDHGZNIBBNLVL3SNLRYTP15DWXFANPUY5UHZGZ9I89JNPKR6YMNJTSNX9JF0UZLQD1PPQR6QHBKK47UXWG67MWD6DARBXRAQB6D0VMXF7S9LO3U9VZXKW8FCAP9G1UVLU1UJHWQVSEYXDO9JKOKPT13XAURBBNSHKS3B1EILJBHBNIEHEGDAJN6KNZW14F9BC4F3RJOIDLR1BQKWL1BINK4AWUXLXGJ29R3AQOZZVRRI7HL00493EIP544F8NZSZVGC1XSGIJ1V1CHZ6GESR2EXIH5F896U1LKTU789TVAIVR57A1Q649YWDNA94L9D55X206HAXT0ARIJWZX3KG7WIOCKL3RR41U9AABE1E75ZOV5I1A4M07ZI8F4HB6H7CMH2KREQO65MIN98WA47MFOM0SIUVHBOK1383UXF6ZGMFKWX9MNJASVEN4Y01L3A31KENYA6KYAA4DJT4JESBL8TL694HOFEQ64O1OXJT5S0QSQ9YIY0R0UPSI1ACDERCZ8N1Z6CLOHG50NQ7208WBRQSG2G8CV2MHCWW1F4DPCKQUEJIFNSYZCIJRBKNUHXE6HGOAFG6EOMT567RXE7U13ETENK9BE8QZK9AQ9YDS5PX0VPKEDC6S5I2GITMK675QPZI7JEHB0O1R1VO26DDVGQBW9HWWO9FAUI1YL2ZX0MGJF38Y8D13JUBQW10ACS0DDS7RYRI5AGPV912DQ8JGRZOKYWDT0HTHB0B5Y6RUX8KF41C4I0SF1K52X5OGUD361ITVOCMATMPBZL7N4LNU7L5IWRQOOFFC20AXJ381B7D22O8JLK576V0YBY153RL0YF7QCIBNZBXY11BUOYJKYR8RBUJCEFDG440K2FQAVQUEY3SSRM1M5GWNXS3MX8P3J8TTBGG1ALCFKHQ79BNIA3XLP1HBHIMTLDQYWGMXMHRY0RU7HKPUTKZ7U2ITKVJ87UK3D1IOMHNJDNSQ051XNXG872LAGGZ1DP9M643ACRPZU2FALBSMI2IZSOM45AAS2NU8FKR45GZ7RXHR45W4LUF99KBJBNKW9QSU3A17AJY74YK8TLCZ0D8O1UIRMGDMF9B8IW2E55U9N47MZPNDET4UY7KRWWM06RCM8V3PC1K0LNKIOI5WGU1KYT961XPBAYH92WC2HJLDMOZV45LVABWGET0FO1ECPKFEP0P0E2WP94L9A3817KMB2UF3PEEFRQYOD22UZNPJQVRV2YK6GAD1QRDY2LGI69VVNO1QQ6ES7PJVE3EVXL3RL3D5BDJCN1BJNYUBDXENVB2ZCJZ8GL99WQ26QQE4331CGVW33F7DZTBVFFFBCABJDPP8SBLWXS9NJTDAKW6ODPFXBM2K6EW6ETKOA4SAQWVO8T890M3LKY2VB7VIVTY1FEGY99C3DS06L9OHKP94YV3PC6CO1VBY506TE3N1UNGR16GWC5DLYS1B962L5B10IQGNL14W9YE",  // ❌ ACTUAL "7L2CB59EJLABVRPDPOI6L5V5GNU5YV52BKKTPRCL35OTSXYPDQD9NMAN47LTF0MVWSR8YUJ15DHTCYRK9XG0HGKR34LTVYR08NNR46RJ8F8UI1F6W4V1Z3LRZYK3EFL4Q8T0FELRYDQ5IAYNN0HZJP294DXGQ8UQ9LWEVDS67211DGV1RE8VSUBCCJ1D44IPD02IKWC23E40CLV9DQQCSVLQ52ZQFQXQDE5A0QPNZ6LAX95D7ASJNEDD6HINHNQCVGCU26G0DF4UBSFVRH08ZNHM73BTOJLN9JSJBE4JBNV1SIOT1WRF6IDJPHM4BEPEV0ZP0EMMV53PZ9PL6H4J988GDBOITSFJH95ALUS4WGBMK0SF1SITFNY5JA95EY27XVAD8E4RLHJ8OU4FZTRCAJNCH7UX3799RA0V1X7GF57FF4POK11R0HR7IISH1M67YPFTHHYPA7E9VK5VIE7JJ2XS28Z3BUXR2KTTLA212NKFJN6HUU09MG3VSOPNCSPIJU7BGJA6KMCZB9ORVSSO3EYTJQ5WAGBXB15NGD1GRU5LD5AOJ282AKBSZ8M2Q5A1E1Q7TPQ5AW5B4G78E7X77EVJWRCX4WRMWLX403GFGU12HI3DURF3EU978K9PRGS7B1KX0Q9TNHSJXAVXKJ3BZ1EK9ZCX1FHTJ3KXNC1RUXP3H2KLWXN7IDZJI2L3RRW0ZKU10MJPF6WMS0GANVZTKZDZ97QFZKES0JXY6NGNMNKI6IXV4GYD5X7LA9B3EVMBEDI7BHCRBLBM0PJ8LXWCNEP84087LYX4OOHC9LGHFM9G9W2NJH3U1GKE05OND9ZKI7ADPK3PN8M89SGFT4LM4DGXZ658XLAOT3W9SWUGR6PG8GM515S3M756RKR6HQ3MH3GV19C893MSQ0Z85RJ6C05K068GDJFZIYMTC1UTBNR3MGJEEU8DOLC0LHIHM6KZG2UQIOAV8QNAVOECH0APCPSMXJTUOL1LXEO83TPXOWVAJ7HNXVMMD6JCKMGXSBMRC9I0L3NFTS2RFM5YLAMKMP68NFOULRGV19O71HUW8AAO4WAESXCMO1VY5RKMHL1519R8OLAHF6KLTB6X88L3MXG08OW1IM4HGFV0SBT1QV7HF41DQZOBR0XRDXAA6Q1ST7XQLH1PINJJB7E5CKB31TTASBP9DJ1BRFKFDTDVYLPONOLU3O33O9BQMD2S4AUZBS5MP2ZVWSSOJY6DG9S4O5RUW6TEWT94611UXF0VE85YP2D2J6OCO9L6WQ8VZ20V81U7DLJV4BWGE27Z69LH3FFT8PB53HB72566SRBVFCG9KHG8E6PW2CBHRHCDRE93RVXJFNZWNIQAVEETZTCHF0VF9NE1AR0WLYESPNOBXG4TYC1HTYFUH6V12JD6RBMVE18VCOQ6H87F00ZPEXQCB2P5S15OKKW1GCOOL77XFLBM1RLCPJ0F2HITIFTVBNAXROW0WANRW7TX7K697W7N4J6EUIDAHE9AHUOUE2GXS71QCXHXNEY4LZDHGZNIBBNLVL3SNLRYTP15DWXFANPUY5UHZGZ9I89JNPKR6YMNJTSNX9JF0UZLQD1PPQR6QHBKK47UXWG67MWD6DARBXRAQB6D0VMXF7S9LO3U9VZXKW8FCAP9G1UVLU1UJHWQVSEYXDO9JKOKPT13XAURBBNSHKS3B1EILJBHBNIEHEGDAJN6KNZW14F9BC4F3RJOIDLR1BQKWL1BINK4AWUXLXGJ29R3AQOZZVRRI7HL00493EIP544F8NZSZVGC1XSGIJ1V1CHZ6GESR2EXIH5F896U1LKTU789TVAIVR57A1Q649YWDNA94L9D55X206HAXT0ARIJWZX3KG7WIOCKL3RR41U9AABE1E75ZOV5I1A4M07ZI8F4HB6H7CMH2KREQO65MIN98WA47MFOM0SIUVHBOK1383UXF6ZGMFKWX9MNJASVEN4Y01L3A31KENYA6KYAA4DJT4JESBL8TL694HOFEQ64O1OXJT5S0QSQ9YIY0R0UPSI1ACDERCZ8N1Z6CLOHG50NQ7208WBRQSG2G8CV2MHCWW1F4DPCKQUEJIFNSYZCIJRBKNUHXE6HGOAFG6EOMT567RXE7U13ETENK9BE8QZK9AQ9YDS5PX0VPKEDC6S5I2GITMK675QPZI7JEHB0O1R1VO26DDVGQBW9HWWO9FAUI1YL2ZX0MGJF38Y8D13JUBQW10ACS0DDS7RYRI5AGPV912DQ8JGRZOKYWDT0HTHB0B5Y6RUX8KF41C4I0SF1K52X5OGUD361ITVOCMATMPBZL7N4LNU7L5IWRQOOFFC20AXJ381B7D22O8JLK576V0YBY153RL0YF7QCIBNZBXY11BUOYJKYR8RBUJCEFDG440K2FQAVQUEY3SSRM1M5GWNXS3MX8P3J8TTBGG1ALCFKHQ79BNIA3XLP1HBHIMTLDQYWGMXMHRY0RU7HKPUTKZ7U2ITKVJ87UK3D1IOMHNJDNSQ051XNXG872LAGGZ1DP9M643ACRPZU2FALBSMI2IZSOM45AAS2NU8FKR45GZ7RXHR45W4LUF99KBJBNKW9QSU3A17AJY74YK8TLCZ0D8O1UIRMGDMF9B8IW2E55U9N47MZPNDET4UY7KRWWM06RCM8V3PC1K0LNKIOI5WGU1KYT961XPBAYH92WC2HJLDMOZV45LVABWGET0FO1ECPKFEP0P0E2WP94L9A3817KMB2UF3PEEFRQYOD22UZNPJQVRV2YK6GAD1QRDY2LGI69VVNO1QQ6ES7PJVE3EVXL3RL3D5BDJCN1BJNYUBDXENVB2ZCJZ8GL99WQ26QQE4331CGVW33F7DZTBVFFFBCABJDPP8SBLWXS9NJTDAKW6ODPFXBM2K6EW6ETKOA4SAQWVO8T890M3LKY2VB7VIVTY1FEGY99C3DS06L9OHKP94YV3PC6CO1VBY506TE3N1UNGR16GWC5DLYS1B962L5B10IQGNL14W9YE" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `7L2CB59EJLABVRPDPOI6L5V5GNU5YV52BKKTPRCL35OTSXYPDQD9NMAN47LTF0MVWSR8YUJ15DHTCYRK9XG0HGKR34LTVYR08NNR46RJ8F8UI1F6W4V1Z3LRZYK3EFL4Q8T0FELRYDQ5IAYNN0HZJP294DXGQ8UQ9LWEVDS67211DGV1RE8VSUBCCJ1D44IPD02IKWC23E40CLV9DQQCSVLQ52ZQFQXQDE5A0QPNZ6LAX95D7ASJNEDD6HINHNQCVGCU26G0DF4UBSFVRH08ZNHM73BTOJLN9JSJBE4JBNV1SIOT1WRF6IDJPHM4BEPEV0ZP0EMMV53PZ9PL6H4J988GDBOITSFJH95ALUS4WGBMK0SF1SITFNY5JA95EY27XVAD8E4RLHJ8OU4FZTRCAJNCH7UX3799RA0V1X7GF57FF4POK11R0HR7IISH1M67YPFTHHYPA7E9VK5VIE7JJ2XS28Z3BUXR2KTTLA212NKFJN6HUU09MG3VSOPNCSPIJU7BGJA6KMCZB9ORVSSO3EYTJQ5WAGBXB15NGD1GRU5LD5AOJ282AKBSZ8M2Q5A1E1Q7TPQ5AW5B4G78E7X77EVJWRCX4WRMWLX403GFGU12HI3DURF3EU978K9PRGS7B1KX0Q9TNHSJXAVXKJ3BZ1EK9ZCX1FHTJ3KXNC1RUXP3H2KLWXN7IDZJI2L3RRW0ZKU10MJPF6WMS0GANVZTKZDZ97QFZKES0JXY6NGNMNKI6IXV4GYD5X7LA9B3EVMBEDI7BHCRBLBM0PJ8LXWCNEP84087LYX4OOHC9LGHFM9G9W2NJH3U1GKE05OND9ZKI7ADPK3PN8M89SGFT4LM4DGXZ658XLAOT3W9SWUGR6PG8GM515S3M756RKR6HQ3MH3GV19C893MSQ0Z85RJ6C05K068GDJFZIYMTC1UTBNR3MGJEEU8DOLC0LHIHM6KZG2UQIOAV8QNAVOECH0APCPSMXJTUOL1LXEO83TPXOWVAJ7HNXVMMD6JCKMGXSBMRC9I0L3NFTS2RFM5YLAMKMP68NFOULRGV19O71HUW8AAO4WAESXCMO1VY5RKMHL1519R8OLAHF6KLTB6X88L3MXG08OW1IM4HGFV0SBT1QV7HF41DQZOBR0XRDXAA6Q1ST7XQLH1PINJJB7E5CKB31TTASBP9DJ1BRFKFDTDVYLPONOLU3O33O9BQMD2S4AUZBS5MP2ZVWSSOJY6DG9S4O5RUW6TEWT94611UXF0VE85YP2D2J6OCO9L6WQ8VZ20V81U7DLJV4BWGE27Z69LH3FFT8PB53HB72566SRBVFCG9KHG8E6PW2CBHRHCDRE93RVXJFNZWNIQAVEETZTCHF0VF9NE1AR0WLYESPNOBXG4TYC1HTYFUH6V12JD6RBMVE18VCOQ6H87F00ZPEXQCB2P5S15OKKW1GCOOL77XFLBM1RLCPJ0F2HITIFTVBNAXROW0WANRW7TX7K697W7N4J6EUIDAHE9AHUOUE2GXS71QCXHXNEY4LZDHGZNIBBNLVL3SNLRYTP15DWXFANPUY5UHZGZ9I89JNPKR6YMNJTSNX9JF0UZLQD1PPQR6QHBKK47UXWG67MWD6DARBXRAQB6D0VMXF7S9LO3U9VZXKW8FCAP9G1UVLU1UJHWQVSEYXDO9JKOKPT13XAURBBNSHKS3B1EILJBHBNIEHEGDAJN6KNZW14F9BC4F3RJOIDLR1BQKWL1BINK4AWUXLXGJ29R3AQOZZVRRI7HL00493EIP544F8NZSZVGC1XSGIJ1V1CHZ6GESR2EXIH5F896U1LKTU789TVAIVR57A1Q649YWDNA94L9D55X206HAXT0ARIJWZX3KG7WIOCKL3RR41U9AABE1E75ZOV5I1A4M07ZI8F4HB6H7CMH2KREQO65MIN98WA47MFOM0SIUVHBOK1383UXF6ZGMFKWX9MNJASVEN4Y01L3A31KENYA6KYAA4DJT4JESBL8TL694HOFEQ64O1OXJT5S0QSQ9YIY0R0UPSI1ACDERCZ8N1Z6CLOHG50NQ7208WBRQSG2G8CV2MHCWW1F4DPCKQUEJIFNSYZCIJRBKNUHXE6HGOAFG6EOMT567RXE7U13ETENK9BE8QZK9AQ9YDS5PX0VPKEDC6S5I2GITMK675QPZI7JEHB0O1R1VO26DDVGQBW9HWWO9FAUI1YL2ZX0MGJF38Y8D13JUBQW10ACS0DDS7RYRI5AGPV912DQ8JGRZOKYWDT0HTHB0B5Y6RUX8KF41C4I0SF1K52X5OGUD361ITVOCMATMPBZL7N4LNU7L5IWRQOOFFC20AXJ381B7D22O8JLK576V0YBY153RL0YF7QCIBNZBXY11BUOYJKYR8RBUJCEFDG440K2FQAVQUEY3SSRM1M5GWNXS3MX8P3J8TTBGG1ALCFKHQ79BNIA3XLP1HBHIMTLDQYWGMXMHRY0RU7HKPUTKZ7U2ITKVJ87UK3D1IOMHNJDNSQ051XNXG872LAGGZ1DP9M643ACRPZU2FALBSMI2IZSOM45AAS2NU8FKR45GZ7RXHR45W4LUF99KBJBNKW9QSU3A17AJY74YK8TLCZ0D8O1UIRMGDMF9B8IW2E55U9N47MZPNDET4UY7KRWWM06RCM8V3PC1K0LNKIOI5WGU1KYT961XPBAYH92WC2HJLDMOZV45LVABWGET0FO1ECPKFEP0P0E2WP94L9A3817KMB2UF3PEEFRQYOD22UZNPJQVRV2YK6GAD1QRDY2LGI69VVNO1QQ6ES7PJVE3EVXL3RL3D5BDJCN1BJNYUBDXENVB2ZCJZ8GL99WQ26QQE4331CGVW33F7DZTBVFFFBCABJDPP8SBLWXS9NJTDAKW6ODPFXBM2K6EW6ETKOA4SAQWVO8T890M3LKY2VB7VIVTY1FEGY99C3DS06L9OHKP94YV3PC6CO1VBY506TE3N1UNGR16GWC5DLYS1B962L5B10IQGNL14W9YE` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with '7L2C'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-019611.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019611.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>7L2CB59EJLABVRPDPOI6L5V5GNU5YV52BKKTPRCL35OTSXYPDQD9NMAN47LTF0MVWSR8YUJ15DHTCYRK9XG0HGKR34LTVYR08NNR46RJ8F8UI1F6W4V1Z3LRZYK3EFL4Q8T0FELRYDQ5IAYNN0HZJP294DXGQ8UQ9LWEVDS67211DGV1RE8VSUBCCJ1D44IPD02IKWC23E40CLV9DQQCSVLQ52ZQFQXQDE5A0QPNZ6LAX95D7ASJNEDD6HINHNQCVGCU26G0DF4UBSFVRH08ZNHM73BTOJLN9JSJBE4JBNV1SIOT1WRF6IDJPHM4BEPEV0ZP0EMMV53PZ9PL6H4J988GDBOITSFJH95ALUS4WGBMK0SF1SITFNY5JA95EY27XVAD8E4RLHJ8OU4FZTRCAJNCH7UX3799RA0V1X7GF57FF4POK11R0HR7IISH1M67YPFTHHYPA7E9VK5VIE7JJ2XS28Z3BUXR2KTTLA212NKFJN6HUU09MG3VSOPNCSPIJU7BGJA6KMCZB9ORVSSO3EYTJQ5WAGBXB15NGD1GRU5LD5AOJ282AKBSZ8M2Q5A1E1Q7TPQ5AW5B4G78E7X77EVJWRCX4WRMWLX403GFGU12HI3DURF3EU978K9PRGS7B1KX0Q9TNHSJXAVXKJ3BZ1EK9ZCX1FHTJ3KXNC1RUXP3H2KLWXN7IDZJI2L3RRW0ZKU10MJPF6WMS0GANVZTKZDZ97QFZKES0JXY6NGNMNKI6IXV4GYD5X7LA9B3EVMBEDI7BHCRBLBM0PJ8LXWCNEP84087LYX4OOHC9LGHFM9G9W2NJH3U1GKE05OND9ZKI7ADPK3PN8M89SGFT4LM4DGXZ658XLAOT3W9SWUGR6PG8GM515S3M756RKR6HQ3MH3GV19C893MSQ0Z85RJ6C05K068GDJFZIYMTC1UTBNR3MGJEEU8DOLC0LHIHM6KZG2UQIOAV8QNAVOECH0APCPSMXJTUOL1LXEO83TPXOWVAJ7HNXVMMD6JCKMGXSBMRC9I0L3NFTS2RFM5YLAMKMP68NFOULRGV19O71HUW8AAO4WAESXCMO1VY5RKMHL1519R8OLAHF6KLTB6X88L3MXG08OW1IM4HGFV0SBT1QV7HF41DQZOBR0XRDXAA6Q1ST7XQLH1PINJJB7E5CKB31TTASBP9DJ1BRFKFDTDVYLPONOLU3O33O9BQMD2S4AUZBS5MP2ZVWSSOJY6DG9S4O5RUW6TEWT94611UXF0VE85YP2D2J6OCO9L6WQ8VZ20V81U7DLJV4BWGE27Z69LH3FFT8PB53HB72566SRBVFCG9KHG8E6PW2CBHRHCDRE93RVXJFNZWNIQAVEETZTCHF0VF9NE1AR0WLYESPNOBXG4TYC1HTYFUH6V12JD6RBMVE18VCOQ6H87F00ZPEXQCB2P5S15OKKW1GCOOL77XFLBM1RLCPJ0F2HITIFTVBNAXROW0WANRW7TX7K697W7N4J6EUIDAHE9AHUOUE2GXS71QCXHXNEY4LZDHGZNIBBNLVL3SNLRYTP15DWXFANPUY5UHZGZ9I89JNPKR6YMNJTSNX9JF0UZLQD1PPQR6QHBKK47UXWG67MWD6DARBXRAQB6D0VMXF7S9LO3U9VZXKW8FCAP9G1UVLU1UJHWQVSEYXDO9JKOKPT13XAURBBNSHKS3B1EILJBHBNIEHEGDAJN6KNZW14F9BC4F3RJOIDLR1BQKWL1BINK4AWUXLXGJ29R3AQOZZVRRI7HL00493EIP544F8NZSZVGC1XSGIJ1V1CHZ6GESR2EXIH5F896U1LKTU789TVAIVR57A1Q649YWDNA94L9D55X206HAXT0ARIJWZX3KG7WIOCKL3RR41U9AABE1E75ZOV5I1A4M07ZI8F4HB6H7CMH2KREQO65MIN98WA47MFOM0SIUVHBOK1383UXF6ZGMFKWX9MNJASVEN4Y01L3A31KENYA6KYAA4DJT4JESBL8TL694HOFEQ64O1OXJT5S0QSQ9YIY0R0UPSI1ACDERCZ8N1Z6CLOHG50NQ7208WBRQSG2G8CV2MHCWW1F4DPCKQUEJIFNSYZCIJRBKNUHXE6HGOAFG6EOMT567RXE7U13ETENK9BE8QZK9AQ9YDS5PX0VPKEDC6S5I2GITMK675QPZI7JEHB0O1R1VO26DDVGQBW9HWWO9FAUI1YL2ZX0MGJF38Y8D13JUBQW10ACS0DDS7RYRI5AGPV912DQ8JGRZOKYWDT0HTHB0B5Y6RUX8KF41C4I0SF1K52X5OGUD361ITVOCMATMPBZL7N4LNU7L5IWRQOOFFC20AXJ381B7D22O8JLK576V0YBY153RL0YF7QCIBNZBXY11BUOYJKYR8RBUJCEFDG440K2FQAVQUEY3SSRM1M5GWNXS3MX8P3J8TTBGG1ALCFKHQ79BNIA3XLP1HBHIMTLDQYWGMXMHRY0RU7HKPUTKZ7U2ITKVJ87UK3D1IOMHNJDNSQ051XNXG872LAGGZ1DP9M643ACRPZU2FALBSMI2IZSOM45AAS2NU8FKR45GZ7RXHR45W4LUF99KBJBNKW9QSU3A17AJY74YK8TLCZ0D8O1UIRMGDMF9B8IW2E55U9N47MZPNDET4UY7KRWWM06RCM8V3PC1K0LNKIOI5WGU1KYT961XPBAYH92WC2HJLDMOZV45LVABWGET0FO1ECPKFEP0P0E2WP94L9A3817KMB2UF3PEEFRQYOD22UZNPJQVRV2YK6GAD1QRDY2LGI69VVNO1QQ6ES7PJVE3EVXL3RL3D5BDJCN1BJNYUBDXENVB2ZCJZ8GL99WQ26QQE4331CGVW33F7DZTBVFFFBCABJDPP8SBLWXS9NJTDAKW6ODPFXBM2K6EW6ETKOA4SAQWVO8T890M3LKY2VB7VIVTY1FEGY99C3DS06L9OHKP94YV3PC6CO1VBY506TE3N1UNGR16GWC5DLYS1B962L5B10IQGNL14W9YE</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019611</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>G6PA9TRPX8KHP47B6KR85LSIPN4OVK4M8I6G499TN3PXWP2M4GMAU7WXEJTUITL4VFSWB4SRD1PYESYBUULTJD2CNL5TOHUCLH729F5Q0THLSC3BHEEGFT9EF4S2AU9NH6VY8KLIQ5J2IQU4NS9C08Z8SN0JFO68KOM4YUI5QARTNQN2JK2RZHVJKBXB3PUR0KYX9MDV9CUTYBURQQG2S846ZI110YFZ6NGTKW6DMY5P4NWXO3OQ58FZVUIC3K7JLXXTCF4M62XGANBAO688JDZ1VU6H68QS969UYYGATZOCG7R45MT8DZD9O0TFSE9ATK2C9KIS4AIY40QO3ZKOLAL7I00O0QJ4DFCS2U25TBFQQXTEM7YZPTVN7ZC6A0LJ16B49KQLAV6AUXUYR8KFQOGTVDH2FJ9PEDV97P2XYR1EHWPLV70SB1PMOUR2H2ML9O5V1AQKO03RHI37HXR5H793SMA36LV45G7WO8VZIY2HY4Z2CPH0XDTUAUIZ9CIOCWK554P46FR3WOUAUOR7PSFR5H4QHFW1HF7R7QQZXQU6D39RXYAUAWIQ69N46RAXI6HKHSKQUNY752V7ZN8HZ97Q5B1UT80LEDRL3J5YVWDNYBG8SKYO9TUMRZTRGOHPR3FRK92IY7T67AZAXOV5WPD4L7499NEQEB5EBDM4DTB2N85LOBKURUD60UI94HU2ZS87F803L4RAP9M37VM47UVYFYKE90AFWADEN17IOH42I462IQGUHI8302FA0WA0UXBBKKX0CQDUFC7U1V9QHIJZG6U5ZQAE9NEO3OSHVHHTUESLRB4TD5QBTDBBY78CRE6GFHK8884D4O2BQ9RXAKFXD5ZBGQVOBDA8LA5YL7DLWWQAZ387Q3F5H0S279IQW09A1OI4KK28USNBA3E5EKO4CUNALIPW650MEP468YK78MW0AROTZG8BFGZZYBOCAKZZDC93ZW1O52DVQI46QIHJPABI2ZS17G3I97A4JA4ZH7GPF7Q1UCIYBKQNHA9AUGB1DA025NCKUPDZ0T5N5DGQ40ND83XMRVZCYEFSU7NZWOE221VEUKR0F5LJUIKCKXGO2PIZ1Y3GQOMHLUZDG87FPIL3SXQICRBW5207LNGQ1EWQCCDDP32FV37LQZ131TLE1GGZOW9QCA6BE0GS1WCAZSVKUODI2PBP0ZNS68YOGRWOYCU1HKK06QOSL6M1FP8JBKOT6P2BAKF7WTTLX8ICPEGNMSEWSK4JILBOLE8WEQHEIUJNJ5MVPX3TQQQQOGTP7JDUV8J494MW0XKAZQ085FNSGR2T9H8OU4HMGBDHA0ZJ2L047EBPU3LLH31URC22065RR2P8HRCFTDSQB06KD6S6L18YP3G96GKWUL7QNKKHEXRVNLQSWR3BZB2X8W0I3ZBXE3LO7YYOV643K8PSRO8EEIK9PQMBRLZ62JKBQBD3SZZESGVPWD0PM822BHZYGKQJSMQW20PKU10FV8YXOH3W3ZCBZ0PIB2AHW023IWRG3H3KOY9GDJUQ615GLPUJTUADEMBR6V7BIS0L1G6WB1AI9SF3F85TBMQ30UYXOJ0KQY6R0C648H47ROULV4P1M6CXU8PXTTYT1IWD4HFHXG61D6478VUMD8RG0LIGMMXPCFRSKIUE4KAUYLJVJCJMWRZXYLNQZNTNRF51X6HZTH5L6XGP8VRRQF70RGEK0VBVPD1KEKOAQ4ROLEVAY5MKGSOS4QU96Q4BCQSGWEZW25AW9V4BET4JAK1O1B0LLZK9TQIMDXKMS0NL931AMD7QUH02OIP3WAXV51ZDGF420XT34AB2WY3WMHUF63OCAEH6K00B7UYKDT5RYU40AY9IUIBUMKZNIIS9XDXN22EMCJ6LCQWWWMNR525XQTOWZTHNFPB9OSEG56WR62OF0R0P2ZGP2FX9S46OZTMHO9TMI4DQ4W7YRK66G2QZAHYV8O67BEHAU3Y05PUYD21F3SLA9QVOMFOZ55V5JIJ3WUNFF3P18QR8KDA5MAUEBGKBW41G31PTGTXZ6AR2LI7X4DUKAD6A86WIMIVURZA7BNN95SD60FGVQR41RWO7YKIXDQOQSGKTRI56BDLIMQCFQBM8FVFSB83C0CJ3173HDYGKMG534GUMF374NBGS2N8HSFJ7HC4D0RHXLGZBS5C9T0RW4BRYOMCWODJNY3G9JPJLXKCGH9SA2KW15NVASP3TTJZJPDVUHIO7NWKQ356AHZYO01KQU4IQ4AAECOVI908MSBYQR3GYIGCD11VMJP5KFQPY8D84205XIUKJJ6PHK0B68EYPNQGLGA3EAK0RPX6BHBWLZHH0ZM6VYTKOQCA4HHB7UZ57NOX7HJ6UHR003X9115IIHOD227T5DS9IWCXL56G1DANZMUGIWV1LJ5JX9YTF0VV0E7BS4DZTRN9X3BXL2G6LET4I4OW1GKFSL45GF4ZMPCE9SUPXTQMVAAW08E9XV16VK3ZMZDBI9I357BLDV1F8I8XTKEE2XCVDY1H63A162DC4URWG04D0CZJIP3RMCM63OU9YVJICD45RXAHZ8PUNCZHS8HX4JE5XU4ZVYPF5BY19USWYDK5NLWTLZ1QJTT0OG4WY45YUU3BWYDM1VT2AZYHNO1786TKSA00YXTGYYDXUZH1EOD76EO1BJA04M7QOZTZBFRXIGGY3Y0P3Y9ZBIJZTV0Z1MQW9J5BKPQQNV66YQLLE3E7XUYKHWEAVKPOV4MOELNIVOG80HLETOILGTW1Y22AHPWYIYTJWZ69EGBRPG8E7TSS84WT03HXFWVBNFMSH5UT89DEHA6ZK4V3K7XI3DA7KZHC4DYS3XLYMAOYEIBN65C0Q66KGDR0URC5MHS4SEBSI3SE6CN71UODY6OT8Z2V2QZA32JWV4DZDFQWXD48UNZXTYFOHGBDV0BBT0PALHE519R1D2QGWFNDA9N4OJYG7I6SV5Y3IKR64OT12DGFOO4O0PNAS8SZ7GSBWMBK0F</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019718</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>SEVP5WWZCZFIYQ2IEVIX75BDLKR9GHGIR9D594JDZEDYWDGO0OSGS9RIJQ5UCLRI3XSBKI4IX6EW8GH81ILTV2M2PHCCC1TQ3IWA72U8H1U8QBIXBNBMRKNIM3OUVYBJ4QLZ1CS5FJ9R7P683D8R3A0BKM1K27I03KYU3Y2HQIZR54T17C0BHW3LO9VOBSRYRCEG54YZLHGJ9M4OQ8A6D8OHWX1ZAR9NE81DWDF7Z8BRMABG5FYBFHDZQ81OFZTA4VYP81X2B95FHLAH7RMX0USQTUGMZLY63GTU4HYQ4N94N608N6ZHTMYJ77ZUK44F7ZYUG40X9I4WZZ0TV7K2YGEIKTHXSD9LR4Y5O0CT2SHIOCZT9K05H9K1P01U52RVJD4UFC9Z8Q78Z5KE0WYS1AA1LAVK0JWJLXL1AKGP18EIIHXEKTH7WMB6JAZKSHSHNBBQQ77EZKPWKIZB8SM848LOLQ2CQMISJC9A9H9QM0O8L3XMUS9I3SFC0VVJIFFY7RMDU4OGP2JBHWI6CNSQMOYZLYB9PT55A1LIXXP7WHO0U4ZXZ4D7G48U5IQ0S7105S3P8SFZC3RX81OIQW5FPOLDY1KO3BEUUFYJJMRP0WBE8MEMEYYKE68OQ57NCL4WJFOY033V8ENTASL0L31IJ8GVUDXE4D8IAQKZKL7JFNBZC4GZCTDFTUMYELNAQ2E9MVWDFOEE82PVHL1F5BZ9FE69XAN70O2VHHGZI1DYA0LF654ONINAM6VI88YB67PHCAX608QC8UJX73MPE6M8AWIQNG0PQ5TW92J07C6PDBVDZSQX1HP46I330LTB7RU96CP7YJ4CU4828O1EDB7XR744LCU4D3MU8V4HEEBUZ07N25XPWMZ7JCG9MDO6ZGNL4KNEJMUTAGVPWJHTSLTHKU46LMPQPXF64IUIAZ6UZCBNMLR282WOCBA9CGYGLBHSNWUE7A8036F215KG7C3LMRFJAMP6A835PIK377DUYA7NE5UZYUTGWOFJAIWKIRKATQYYK6AD0XGS8N0W2WV2MLUJ9E501AJ6DQ8UMYRYGC00RV7N64I998WDEGTF6KZVGXW4NUSBR4QOE3KS1W3SMWHOTSNH0CDE2DKLXN4DMMGA2AJ8KC38KB23FKZGOPNMFOHRPGBGZZXWKKW9KEL5WAHVA3CHS8UZ3BAR6Y59LX0A5WF2GN9QZDOLKSJOWB4WYLOBRO4AHVZY031HZLI740B2N4Z0JEV3UC923P9M4B3I5PSF0OGQKKAJIHUSF6ZRM8Y0WIJRVHUSK35XG7KNSDD48HO89DIBS5SX5MW5LDBL9GDNRTHJ56AMZ1Y56056E269C7LWE0PFI7QD8HWE551N5KGY28Q2OYHRL51D9HTHJ4IU8WLLJ975GV1DQASYI3KE36CEZ8BB2SWZXCV5ORE3YCX7DZ7SKUDL0VCB3ZFC6RCGBB4BCBOHFAAJY1NC6JU8ZBWDTW6G53JOFYBI9KB218Q8JLEKUA88KWN7V9195WJLHV6W9GFYNUROQ134DUAKE3PN4C7OWJQMQHNCMBA48RTPX1HTZDEY5Q8QAZZ0JJGIV9KHXZ6P1MMVBBIYEWA8OM1YTM951VWU5NCZEK131DQ2XLQDGAZMRWKY9JN663OC1BNA20RN5T9C7GGNO2KI3R34DLMWM29AXJSM139RAQTG30MIB0TXY6IESFSWOH9EN7AAPB0THU0OMTDKUX4EUCYOGIQPDZBWJYDBR10JKG85I89N1S3G3GWPB6OEOR99T8YVEW9DNVBXVDZZDPXNSZDB931BWHJG1CMNNAQN66HD665E0F3K7O8IVBXX8GM7DWQLCFGM559P52XG8482QE7XF2M4D1TANILT77C4OLIZ7EJC040GD52V7RR2I2YADPVOZFP3SHL7LRNCMNSQ7BI12WWDFKJ7JY5SRVQBFF91JKGYAMERAXMU4R9ZT6M6P2RH2CY3OOAQSX54WE5EUNU0AZIMHKQ3UVZ54R6WEHAJN7I2HGSFYLU9U0DRT6HB6TYE6IUV82C5Q3M121QLLHRZIYOB8MHITY8FPHSUSKMRIMZ99CQ62L33DERJAJXPXVS6W2GQTRFZI3FS55LXSNAJNBRN4MB6FKV1LNO7TBHLU7ME9TSWWXAETC02N5GEKN407W4IEXACBWVKQJV6EWYPUFV8CDR61SK04N6HNO5VRILI3NHCGOUIQCN5SJ7ISMTC8TDYKBD3XXRQ8WCZNRXKXWN96MS8795HFGGB6VVQTG0DB45LQ7M9MREFJIOVGX433E6XTCE1Z3PN0RR7R4WWVOIET9KYU8GJI8WBO58T09Y0FYKD48D2ZCS24V89I3AXI12PPB2MIP0TX7C3BSDTWTDP93R6Q93FA7V1RQTBV3SPM7LD7R8DROZYFRQSPYM77UZ2PO6W82YBI7NM8EU3CDZW05IX8OF65I48EQPC8PLI4MXZQN8YUG938U5LQO3I72Q2QFX6YYNJ240WC2TGRJDWJNCKAIFQ4A6EJHDYC5AJ1B417DW2G9SX0C7X3JE808940W945YX1EXI4GQ9U5CB8CA7LHE9RWGPM09QKOS31VRNHI7WJA34VQ7QBW051HAD7BFDYN8X2I7K36GBTREVXQ2VMGBP3WEJO2JGT7GMSAA1KV5AGGA3HGBRA885OBJ1AD7HJQ5O2ZEQUC4BMWPEL5K8CGDA9NDAH146C69ZDM5CD8CBUIJ0WMBBB87G5IBAXWTV7FW3DBEYL8PELIGQB2C2S6IJ33Z0DKMD6UDNNEL3MGOAE7DDEBI83APM331OK1509CBVZ9XLJGD3ELTFQA2P6GEUM5TY4FDZEEFRO3GHADZO5NCPBZZK7W670CEBJK9P99ZYHHKZ1NA0P0KUDD4HRQLWKEDEF1LNVA0V4K1G39TO0NRBKMXII5S71S7Q3RGOXMYLMS3IXF7L8FJ8BDRNDNJ3ZI2OY6L9T3W418J3FWI90YF6L2PX6D4B7QX3VV</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019684</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>VQQRAEW29WQSW5GHIBM0RZSBOSRW7LB3T9WBTLBDO44Q63H1DIGA3B2B12A15T27FSGFG5JUCYUBGU7PXLMV8QY9DAOIKQ2DCVMBRF746TXZRM88BGWQA8AAX7C3GOSONE0Y87TMS6AU66RMOBV6AF4YOWMCCJUB0ITSZ9LUIDAV3LSJ1CYJORY4BIXS2YLDOZMQDR1GSUG8JXE9Q36D5WDHBW9ROJ741GN979Z5JR6IB6SV2SFV4WBW3I1NNA2FIK5A1PZVBNVHQRBWT8IC6FYALMCP4076HQ4JD8NL7X6LU8YJ35BBWSRZQ51UF6TFAKXCJH2ANG58Z1Q5HKTRIF8HQ9OND5XRXKJOB7GU516AEUCHU2RY4TZX0QTEYZW1CL5A7YGDDD8TFGVI0EFHVVF3EAHM0TVA8D4U52ZRI31T198A59HZ8URBM0LS348TFOB2ICKXUVGKEZ7S5ZD1ITI9XHWKZ65PO65EWA0K6PZ7TXS0DMMC38YFDQCPVEHYCB5MWR7Z384IOH6LEXJ83753XC15ENRSDIF19D1SXWVK2YKCK1N7QI3IBWTUXB2HKE06I4W8V6IS8D0XDMM0LLYI46246RVFV01KVDHLZKJDVW2H0DZL7KLLBCTGNUU3XT3I5THUWDGZUJTEYM9AX0F4KUZR5LW7I2GI2NCYMDLSQ4OYFLIQUY5B9OFJIX33SHQKJFBHZEL4CG73XV73GOQSN3H876JG3H2RUFF5VW86OQWZGYYP4HUXDYM077BRPM1WTXDD8R0P4TQXQBGEQOC4YII12U6AO04VD25EYWT8IVXKLV5MMSMHPAVHKV47BFL7PBAHLX41W51GRNS992KJKRK6JAI8Z0K3IEQN2REKV7CAERBJKN4SJ4ADAO76TSTKQE2OKP4994HCP2MRRK5WDY2UO08APXGBNTYT2QJUGNR29A94BHFVMPYYOHABPNUK863DM4MR3F710F83EUOJQ2A2I492DFBLCF7OFXSIZUOH0TJ0694YHLYIT9T4LZX82XWP045H676D8QR8TSO4DGK0GIN2ZCRFQMVZJDL3AIRKDR6TPVKB7VKCC9N0QBM4SDBE42BGHIK5J091J6MN9AAD04PN1YVO7SB99HCWH6K69WNSTQ5SKFQV5A7X7GJE79593RZ4JEYKNCWCYDGPBFB2P0VSKLX2O3CMWBLW70BIXT319UM7KEZCLIDCJGJXALK1A5YU6A5SNZ7SQEH36NUQVTWIN277ENTO9D202BEEZ6RFAHVOTEYOMJ5B3COX52KSA9IYSCCCGEDCULXS8X3S4MRG2BHMWR3THRU6BIQD5RT7CLISJXANMG4YOS4VJH0DYTBHE9APSW9J7RPIXBO61Y1GHB8I2VGK5PVTLY4XR54U2MPRRIO2QBT1DGHSUEMPWTGIRNYRVH039AFWCI3P89F3MM1JXTOPQD74J3Z655KBWS9AA78RPTXFXUOERTB95CAOY035Y68FUAP8CUOTMHDYQ4Z6DYK1VSM43KYX4914SD3WH479K2TMFEAX6NLXIOTEO08BNE721ITEAULLID35ZDWGYXAQEBD7ZI2SV00KX1RXFYHNJ5BTZEDCRCDZZQSNHI6ZL8U6OB05RMWNT7DBG78G529DVXKUPVNTN0FBA87JSG164MXR588MIBYQDZJL0KCPXPXA3FUUC3N1UY8E3ORPAOOCT05SCAOF2MZ5NQZKJU4AGAKP9DLF84AQM83ZXZNBSWN1JK9NCJGXZAGIWREMMPP5RTYVC3VLDA7YQF8D1CHCVNPZD72TWV426Z09GJZSCWCMTG53DGKKQHSZY8LTQNOUUJXUXV8O2NKOW4LU9UND1YQ95GU94RTRJRSSQ7KCW19YZ1IWXIEOQD9FDUTEII9TTE7YIY0FT0IGFCWXT9FAWBETZUFI4LSR9VDEBKCE941VGCM3TF5Y530145YTU9JNWVSOQA3768KRNDD7KWT4KLVD17LA6COCTJ40G57GMPNE9A0P0BXP7MNFUJE54A3G6SHHVNGZ1U1HTQM5DKHTIOAR0857WIUSCHJ4V5SHB5LEXCSJH0PLL6UPZLDIY0PRTA3V9YX9Q99D5PW0BA4FALTK00XRVP98PC87Y9UYT7VQ93W5OD2PFU4EMADEAG74V8XWL5WTWA35N1EMUJ426PQRCIO5PS1RU8EIR875MCU0UEALVKBATMJSDE85M6FHYPWL6OFAODN3363YBAGPH16SCFB2WFT8DA1ZLUNSIXXMKZXKW0D5GKP3LKSEG5BPRAFYV1801IAVCZZRGLW9LBIPNPSMYS8C93M0PIW5GBCFKATEE4GNIPFJGCZ8C8TFQAVYZAWBFKUHN41PD1WW78CYAEU6FU4B2FEDJO8WDQJC2M7LNICR42SV7WC10YHEH3ESCV56GJXNXLR92I0HWA6CKBPGH77AHIRRE5JAPJ82YWTMCUSAMIGRJ50TDGJJHNQRKQWYLKNG2DCCWI5AJ8N130FO81QNRQDMXWZSLQDWN18EQTCFQJ32SGXNIEYX3DEJV7LAKDW6UDRZ39O7UGGZYOYWOAFL6LVQ6I820SDHIZCMOOV9CKVHMRCDMHQ05D76PNRWSM921250QXE0MRMU6X6JVYXLQZSWDO1FY6UYL2O1TMJZQMHDE28X6LAD2YPOL2SI3HHCXP35F83AHSFQCZDX2NP78X3EDJK75XVDE8X9YLCB1YCLAY5NT8J3TJV79E0EVU1X1E5ZAVP4DT1IFTLXMEAHMT8R8ECE0EMBRRLZMQ068FBVNVOYG2RD0F82FKB0ERHPJOWZQ8DZ5VY6BR4HW3KI90L02QV2TSVRDOCTKFAB8H1EC09FMWFR2SQ9MY0EUMN4EVBA5EMW6FJFMS4VRGE55GW9OTKF01LTVSIVPKMKL6JDZAOOMW05GR9K13B1GEJKJ3AINY20B5IKHS5ZMNB7GAEYFOPE89SUE81686PQQKVTG87YAG462N4KFWQLRK7WEXXFR</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019651</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019630**<br>**Test case IDs:** TC-019630, TC-019668, TC-019702, TC-019736<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019630** (BR70_TS1_TC27) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019668 (BR70_TS2_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019702 (BR70_TS3_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019736 (BR70_TS4_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-019630** (BR70_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019630.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019630.json>))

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
      "AccountNumber": "477580463312595453583570",
      "CardDiscretionaryBlockData": "417509081397221988551829864832983596868478577260501",
      "EncryptedPINBlockData": "605A7C679C23C41515988E0282D1EA85F1E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196301",
      "ApprovalNumber": "SD01M7",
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
          "VariableInformation": "0547"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-019630.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019630.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-019630, TC-019668, TC-019702, TC-019736</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019720**<br>**Test case IDs:** TC-019720<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019720** (BR70_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-019720** (BR70_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019720.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019720.json>))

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
      "AccountNumber": "765940634319899577599072",
      "CardDiscretionaryBlockData": "344428786948286652304937418778570004549741163427508",
      "EncryptedPINBlockData": "BCDCA427FE4443EC96582E3B3F971AEC6C6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197201",
      "ApprovalNumber": "I57LP5",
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
      "TokenPANSuffix": "9408",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-019720.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019720.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-019720</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-019631**<br>**Test case IDs:** TC-019631..TC-019635<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-019631** (BR70_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019632 (BR70_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019633 (BR70_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019634 (BR70_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019635 (BR70_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-019631** (BR70_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-019631.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019631.json>))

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
      "AccountNumber": "897283453458878039550087",
      "CardDiscretionaryBlockData": "987038881808576283459029974139904427834440728822739",
      "EncryptedPINBlockData": "F0BC580D84652EF08EF461E109C3DAB0EAC7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196311",
      "ApprovalNumber": "SD01M7",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019632</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019631</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019635</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019633</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019634</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-019737**<br>**Test case IDs:** TC-019615, TC-019617, TC-019623, TC-019631..TC-019635, TC-019653, TC-019655, TC-019661, TC-019687, TC-019689, TC-019695, TC-019721, TC-019723, TC-019729, TC-019737..TC-019741, TC-019743..TC-019763, TC-019765..TC-019776<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-019615 (BR70_TS1_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019617 (BR70_TS1_TC17) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019623 (BR70_TS1_TC23) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019631 (BR70_TS1_TC28) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019632 (BR70_TS1_TC29) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019633 (BR70_TS1_TC30) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019634 (BR70_TS1_TC31) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019635 (BR70_TS1_TC32) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019653 (BR70_TS2_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019655 (BR70_TS2_TC14) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019661 (BR70_TS2_TC20) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019687 (BR70_TS3_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019689 (BR70_TS3_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019695 (BR70_TS3_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019721 (BR70_TS4_TC13) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019723 (BR70_TS4_TC15) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019729 (BR70_TS4_TC21) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-019737** (BR70_TS5_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019738 (BR70_TS5_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019739 (BR70_TS5_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019740 (BR70_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019741 (BR70_TS5_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019743 (BR70_TS6_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019744 (BR70_TS6_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019745 (BR70_TS6_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019746 (BR70_TS6_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019747 (BR70_TS6_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019748 (BR70_TS6_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019749 (BR70_TS7_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019750 (BR70_TS7_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019751 (BR70_TS7_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019752 (BR70_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019753 (BR70_TS7_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019754 (BR70_TS7_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019755 (BR70_TS8_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019756 (BR70_TS8_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019757 (BR70_TS8_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019758 (BR70_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019759 (BR70_TS8_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019760 (BR70_TS8_TC7) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019761 (BR70_TS9_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019762 (BR70_TS9_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019763 (BR70_TS9_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019765 (BR70_TS10_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019766 (BR70_TS10_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019767 (BR70_TS10_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019768 (BR70_TS10_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019769 (BR70_TS11_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019770 (BR70_TS11_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019771 (BR70_TS11_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019772 (BR70_TS11_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019773 (BR70_TS12_TC1) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019774 (BR70_TS12_TC2) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019775 (BR70_TS12_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019776 (BR70_TS12_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-019737** (BR70_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019737.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019737.json>))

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
      "AccountNumber": "515656258667546268748957",
      "CardDiscretionaryBlockData": "692425813578674680144156093197599475873524664544002",
      "EncryptedPINBlockData": "923EF0C4C4618DDB353EFC3C98E6CE805833",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197371",
      "ApprovalNumber": "Z9W1HB",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-019737.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019737.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-019615 (step 2), TC-019617 (step 2), TC-019623 (step 2), TC-019631, TC-019632, TC-019633, TC-019634, TC-019635, TC-019653 (step 2), TC-019655 (step 2), TC-019661 (step 2), TC-019687 (step 2), TC-019689 (step 2), TC-019695 (step 2), TC-019721 (step 2), TC-019723 (step 2), TC-019729 (step 2), TC-019737, TC-019738, TC-019739, TC-019739 (step 2), TC-019740, TC-019740 (step 2), TC-019741, TC-019743, TC-019744, TC-019745, TC-019745 (step 2), TC-019746, TC-019746 (step 2), TC-019747, TC-019748, TC-019749, TC-019750, TC-019751, TC-019751 (step 2), TC-019752, TC-019752 (step 2), TC-019753, TC-019754, TC-019755, TC-019756, TC-019757, TC-019757 (step 2), TC-019758, TC-019758 (step 2), TC-019759, TC-019760, TC-019761, TC-019762, TC-019763, TC-019765, TC-019766, TC-019767, TC-019768, TC-019769, TC-019770, TC-019771, TC-019772, TC-019773, TC-019774, TC-019775, TC-019776</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019602**<br>**Test case IDs:** TC-019602, TC-019643, TC-019676, TC-019710<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019602** (BR70_TS1_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019643 (BR70_TS2_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019676 (BR70_TS3_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019710 (BR70_TS4_TC6) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-019602** (BR70_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019602.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019602.json>))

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
      "AccountNumber": "477580463312595453583570",
      "CardDiscretionaryBlockData": "417509081397221988551829864832983596868478577260501",
      "EncryptedPINBlockData": "605A7C679C23C41515988E0282D1EA85F1E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196021",
      "ApprovalNumber": "SD01M7",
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
          "VariableInformation": "91204373"  // ❌ ACTUAL "91204373" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `91204373` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '91204373' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-019602.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019602.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>08004383</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019643</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>56036750</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019710</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>71738659</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019676</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>91204373</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019602</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-019628**<br>**Test case IDs:** TC-019628, TC-019666, TC-019700, TC-019734<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019628** (BR70_TS1_TC26) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019666 (BR70_TS2_TC24) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019700 (BR70_TS3_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019734 (BR70_TS4_TC25) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-019628** (BR70_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019628.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019628.json>))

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
      "AccountNumber": "477580463312595453583570",
      "CardDiscretionaryBlockData": "417509081397221988551829864832983596868478577260501",
      "EncryptedPINBlockData": "605A7C679C23C41515988E0282D1EA85F1E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "196281",
      "ApprovalNumber": "SD01M7",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-019628.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019628.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-019628, TC-019666, TC-019700, TC-019734</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019720**<br>**Test case IDs:** TC-019720<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019720** (BR70_TS4_TC12) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-019720** (BR70_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019720.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019720.json>))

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
      "AccountNumber": "765940634319899577599072",
      "CardDiscretionaryBlockData": "344428786948286652304937418778570004549741163427508",
      "EncryptedPINBlockData": "BCDCA427FE4443EC96582E3B3F971AEC6C6A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197201",
      "ApprovalNumber": "I57LP5",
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
      "TokenPANSuffix": "9408",  // ❌ ACTUAL "9408" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `9408` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-019720.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019720.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>9408</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-019720</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-019739**<br>**Test case IDs:** TC-019739..TC-019740, TC-019745..TC-019746, TC-019751..TC-019752, TC-019757..TC-019758<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-019739** (BR70_TS5_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019740 (BR70_TS5_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019745 (BR70_TS6_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019746 (BR70_TS6_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019751 (BR70_TS7_TC3) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019752 (BR70_TS7_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019757 (BR70_TS8_TC4) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019758 (BR70_TS8_TC5) - BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019739** (BR70_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019739.step1.return.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019739.step1.return.json>))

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
      "AccountNumber": "641054736814859601592283",
      "CardDiscretionaryBlockData": "422886553018411658406735694385500850681766151874677",
      "EncryptedPINBlockData": "1BEDB438839A43215A28DB6A6C2D9AC1530F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197391",
      "ApprovalNumber": "M1NBXR",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-019739.step2.void-return.json](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_data/TD-TC-019739.step2.void-return.json>))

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
      "AccountNumber": "641054736814859601592283",
      "CardDiscretionaryBlockData": "422886553018411658406735694385500850681766151874677",
      "EncryptedPINBlockData": "32F7419FE04DD8C1CD1AEC5A85977C6B2C29",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197391",
      "ApprovalNumber": "8NGA8V",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/a_toda_hora_global_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-019739 (step 2), TC-019740 (step 2), TC-019745 (step 2), TC-019746 (step 2), TC-019751 (step 2), TC-019752 (step 2), TC-019757 (step 2), TC-019758 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011322Z` · 2026-12-13 01:13 UTC
