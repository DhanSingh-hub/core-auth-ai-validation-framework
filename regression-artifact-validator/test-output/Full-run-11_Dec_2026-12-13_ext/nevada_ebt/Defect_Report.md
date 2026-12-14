# Full-run-11_Dec - nevada_ebt (BR80 BUYPASS ATL105 Nevada EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/nevada_ebt](<../../../Full-run-11_Dec/nevada_ebt>) - BR `nevada_ebt` (BR80 BUYPASS ATL105 Nevada EBT, build `full-atl105-67a7faea21`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

183 TCs (162 positive / 21 negative; 104 multi-step) · 331 test data files · 112 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `blocked_verification` 183; **status_reasons:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183 (of 183 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 183 of these test cases (status_reasons: `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183).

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

Rules on 100%: 331/331 test data files and 183/183 test cases evaluated by 142 rules; AI review: 31/31 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**12 defects** (10 test data · 2 test design · 0 BR / scenario) in 183 test cases and 331 test data files; High 7 · Medium 4 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>183</td><td>295</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>92</td><td>148</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>96</td><td>100</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>36</td><td>36</td></tr>
<tr><td>5</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-PRG-009</code> Transaction type not supported for EBT processing</td><td>Test design defect</td><td>High</td><td>47</td><td>0</td></tr>
<tr><td>8</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>183</td><td>283</td></tr>
<tr><td>9</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>100</td><td>128</td></tr>
<tr><td>10</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>8</td><td>0</td></tr>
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

**183 test cases · 295 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183<br>**Example:** **TC-021636**<br>**Test case IDs:** TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701..TC-021702, TC-021704..TC-021706, TC-021708..TC-021709, TC-021713..TC-021727, TC-021729..TC-021730, TC-021732..TC-021733, TC-021735..TC-021737, TC-021739..TC-021740, TC-021744..TC-021757, TC-021759..TC-021760, TC-021762..TC-021775, TC-021777..TC-021822, TC-021824..TC-021840, TC-021842..TC-021850<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-021636** (BR80_TS1_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021638 (BR80_TS1_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021639 (BR80_TS1_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021640 (BR80_TS1_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021642 (BR80_TS1_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021643 (BR80_TS1_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021647 (BR80_TS1_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021648 (BR80_TS1_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021649 (BR80_TS1_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021650 (BR80_TS1_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021651 (BR80_TS1_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021652 (BR80_TS1_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021653 (BR80_TS1_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021654 (BR80_TS1_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021655 (BR80_TS1_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021656 (BR80_TS1_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021657 (BR80_TS1_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021658 (BR80_TS1_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021659 (BR80_TS1_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021660 (BR80_TS1_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021661 (BR80_TS1_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021662 (BR80_TS1_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021663 (BR80_TS1_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021666 (BR80_TS1_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021668 (BR80_TS1_TC25) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021669 (BR80_TS1_TC26) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021670 (BR80_TS1_TC27) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021671 (BR80_TS1_TC28) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021672 (BR80_TS2_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021674 (BR80_TS2_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021675 (BR80_TS2_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021676 (BR80_TS2_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021678 (BR80_TS2_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021679 (BR80_TS2_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021683 (BR80_TS2_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021684 (BR80_TS2_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021685 (BR80_TS2_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021686 (BR80_TS2_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021687 (BR80_TS2_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021688 (BR80_TS2_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021689 (BR80_TS2_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021690 (BR80_TS2_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021691 (BR80_TS2_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021692 (BR80_TS2_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021693 (BR80_TS2_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021694 (BR80_TS2_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021695 (BR80_TS2_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021696 (BR80_TS2_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021698 (BR80_TS2_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021699 (BR80_TS2_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021701 (BR80_TS2_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021702 (BR80_TS3_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021704 (BR80_TS3_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021705 (BR80_TS3_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021706 (BR80_TS3_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021708 (BR80_TS3_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021709 (BR80_TS3_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021713 (BR80_TS3_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021714 (BR80_TS3_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021715 (BR80_TS3_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021716 (BR80_TS3_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021717 (BR80_TS3_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021718 (BR80_TS3_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021719 (BR80_TS3_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021720 (BR80_TS3_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021721 (BR80_TS3_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021722 (BR80_TS3_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021723 (BR80_TS3_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021724 (BR80_TS3_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021725 (BR80_TS3_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021726 (BR80_TS3_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021727 (BR80_TS3_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021729 (BR80_TS3_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021730 (BR80_TS3_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021732 (BR80_TS3_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021733 (BR80_TS4_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021735 (BR80_TS4_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021736 (BR80_TS4_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021737 (BR80_TS4_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021739 (BR80_TS4_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021740 (BR80_TS4_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021744 (BR80_TS4_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021745 (BR80_TS4_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021746 (BR80_TS4_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021747 (BR80_TS4_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021748 (BR80_TS4_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021749 (BR80_TS4_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021750 (BR80_TS4_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021751 (BR80_TS4_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021752 (BR80_TS4_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021753 (BR80_TS4_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021754 (BR80_TS4_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021755 (BR80_TS4_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021756 (BR80_TS4_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021757 (BR80_TS4_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021759 (BR80_TS4_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021760 (BR80_TS4_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021762 (BR80_TS4_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021763 (BR80_TS5_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021764 (BR80_TS5_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021765 (BR80_TS5_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021766 (BR80_TS5_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021767 (BR80_TS5_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021768 (BR80_TS5_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021769 (BR80_TS5_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021770 (BR80_TS5_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021771 (BR80_TS5_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021772 (BR80_TS5_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021773 (BR80_TS5_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021774 (BR80_TS5_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021775 (BR80_TS5_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021777 (BR80_TS6_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021778 (BR80_TS6_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021779 (BR80_TS6_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021780 (BR80_TS6_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021781 (BR80_TS6_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021782 (BR80_TS6_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021783 (BR80_TS6_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021784 (BR80_TS6_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021785 (BR80_TS6_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021786 (BR80_TS6_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021787 (BR80_TS6_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021788 (BR80_TS6_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021789 (BR80_TS6_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021790 (BR80_TS6_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021791 (BR80_TS7_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-021792 (BR80_TS7_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021793 (BR80_TS7_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021794 (BR80_TS7_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021795 (BR80_TS7_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021796 (BR80_TS7_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021797 (BR80_TS7_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021798 (BR80_TS7_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021799 (BR80_TS7_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021800 (BR80_TS7_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021801 (BR80_TS7_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021802 (BR80_TS7_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021803 (BR80_TS7_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021804 (BR80_TS7_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021805 (BR80_TS8_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-021806 (BR80_TS8_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021807 (BR80_TS8_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021808 (BR80_TS8_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021809 (BR80_TS8_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021810 (BR80_TS8_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021811 (BR80_TS8_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021812 (BR80_TS8_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021813 (BR80_TS8_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021814 (BR80_TS8_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021815 (BR80_TS8_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021816 (BR80_TS8_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021817 (BR80_TS8_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021818 (BR80_TS8_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021819 (BR80_TS9_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021820 (BR80_TS9_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-021821 (BR80_TS9_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021822 (BR80_TS9_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021824 (BR80_TS10_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021825 (BR80_TS10_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021826 (BR80_TS10_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021827 (BR80_TS10_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021828 (BR80_TS10_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021829 (BR80_TS11_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021830 (BR80_TS11_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021831 (BR80_TS11_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021832 (BR80_TS11_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021833 (BR80_TS11_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021834 (BR80_TS12_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021835 (BR80_TS12_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021836 (BR80_TS12_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021837 (BR80_TS12_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021838 (BR80_TS12_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021839 (BR80_TS13_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-021840 (BR80_TS13_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021842 (BR80_TS14_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-021843 (BR80_TS14_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021844 (BR80_TS14_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021845 (BR80_TS15_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-021846 (BR80_TS15_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021847 (BR80_TS15_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021848 (BR80_TS16_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-021849 (BR80_TS16_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021850 (BR80_TS16_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-021636** (BR80_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",  // ❌ ACTUAL "165" → ✅ EXPECTED: 183  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "449784588363157892220742",
      "CardDiscretionaryBlockData": "848167511512417373361767894610826929422461572059530",
      "EncryptedPINBlockData": "047295B233115587C1522460EA0D935F633F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216361",
      "ApprovalNumber": "MIKPDZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2131573428",
      "JobNumber": "7875854959",
      "DriverIdentificationNumber": "6378304355",
      "FleetEmployeeNumber": "8074723899",
      "License": "4409177816",
      "JobID": "818264935187",
      "Department": "993202832060",
      "CustomerData": "425350286034",
      "UserID": "625303288987",
      "VehicleID": "73293787",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 295 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-021721 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>3</td><td>TC-021845, TC-021846, TC-021847</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-021719 (step 2), TC-021720 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>68</td><td>TC-021702, TC-021704, TC-021705, TC-021706, TC-021708, TC-021709, TC-021713, TC-021714, TC-021715, TC-021716, TC-021717, TC-021717 (step 2), TC-021718, TC-021718 (step 2), TC-021719, TC-021720, TC-021721, TC-021722, TC-021722 (step 2), TC-021722 (step 3), TC-021723, TC-021723 (step 2), TC-021724, TC-021724 (step 2), TC-021724 (step 3), TC-021724 (step 4), TC-021725, TC-021725 (step 2), TC-021726, TC-021726 (step 2), TC-021727, TC-021729, TC-021730, TC-021732, TC-021791, TC-021792, TC-021793, TC-021793 (step 2), TC-021794, TC-021794 (step 2), TC-021795, TC-021795 (step 2), TC-021795 (step 3), TC-021796, TC-021796 (step 2), TC-021796 (step 3), TC-021797, TC-021797 (step 2), TC-021798, TC-021798 (step 2), TC-021799, TC-021799 (step 2), TC-021799 (step 3), TC-021800, TC-021800 (step 2), TC-021801, TC-021801 (step 2), TC-021802, TC-021803, TC-021803 (step 2), TC-021804, TC-021829, TC-021830, TC-021830 (step 2), TC-021831, TC-021831 (step 2), TC-021832, TC-021833</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-021657 (step 2), TC-021690 (step 2), TC-021751 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>8</td><td>TC-021839, TC-021840, TC-021842, TC-021843, TC-021844, TC-021848, TC-021849, TC-021850</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-021655 (step 2), TC-021656 (step 2), TC-021688 (step 2), TC-021689 (step 2), TC-021749 (step 2), TC-021750 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>204</td><td>TC-021636, TC-021638, TC-021639, TC-021640, TC-021642, TC-021643, TC-021647, TC-021648, TC-021649, TC-021650, TC-021651, TC-021652, TC-021653, TC-021653 (step 2), TC-021654, TC-021654 (step 2), TC-021655, TC-021656, TC-021657, TC-021658, TC-021658 (step 2), TC-021658 (step 3), TC-021659, TC-021659 (step 2), TC-021660, TC-021660 (step 2), TC-021660 (step 3), TC-021660 (step 4), TC-021661, TC-021661 (step 2), TC-021662, TC-021662 (step 2), TC-021663, TC-021666, TC-021668, TC-021669, TC-021670, TC-021671, TC-021672, TC-021674, TC-021675, TC-021676, TC-021678, TC-021679, TC-021683, TC-021684, TC-021685, TC-021686, TC-021686 (step 2), TC-021687, TC-021687 (step 2), TC-021688, TC-021689, TC-021690, TC-021691, TC-021691 (step 2), TC-021691 (step 3), TC-021692, TC-021692 (step 2), TC-021693, TC-021693 (step 2), TC-021693 (step 3), TC-021693 (step 4), TC-021694, TC-021694 (step 2), TC-021695, TC-021695 (step 2), TC-021696, TC-021698, TC-021699, TC-021701, TC-021733, TC-021735, TC-021736, TC-021737, TC-021739, TC-021740, TC-021744, TC-021745, TC-021746, TC-021747, TC-021747 (step 2), TC-021748, TC-021748 (step 2), TC-021749, TC-021750, TC-021751, TC-021752, TC-021752 (step 2), TC-021752 (step 3), TC-021753, TC-021753 (step 2), TC-021754, TC-021754 (step 2), TC-021754 (step 3), TC-021754 (step 4), TC-021755, TC-021755 (step 2), TC-021756, TC-021756 (step 2), TC-021757, TC-021759, TC-021760, TC-021762, TC-021763, TC-021764, TC-021765, TC-021765 (step 2), TC-021766, TC-021766 (step 2), TC-021767, TC-021767 (step 2), TC-021767 (step 3), TC-021768, TC-021768 (step 2), TC-021768 (step 3), TC-021769, TC-021769 (step 2), TC-021770, TC-021770 (step 2), TC-021771, TC-021771 (step 2), TC-021771 (step 3), TC-021772, TC-021772 (step 2), TC-021773, TC-021773 (step 2), TC-021774, TC-021775, TC-021775 (step 2), TC-021777, TC-021778, TC-021779, TC-021779 (step 2), TC-021780, TC-021780 (step 2), TC-021781, TC-021781 (step 2), TC-021781 (step 3), TC-021782, TC-021782 (step 2), TC-021782 (step 3), TC-021783, TC-021783 (step 2), TC-021784, TC-021784 (step 2), TC-021785, TC-021785 (step 2), TC-021785 (step 3), TC-021786, TC-021786 (step 2), TC-021787, TC-021787 (step 2), TC-021788, TC-021789, TC-021789 (step 2), TC-021790, TC-021805, TC-021806, TC-021807, TC-021807 (step 2), TC-021808, TC-021808 (step 2), TC-021809, TC-021809 (step 2), TC-021809 (step 3), TC-021810, TC-021810 (step 2), TC-021810 (step 3), TC-021811, TC-021811 (step 2), TC-021812, TC-021812 (step 2), TC-021813, TC-021813 (step 2), TC-021813 (step 3), TC-021814, TC-021814 (step 2), TC-021815, TC-021815 (step 2), TC-021816, TC-021817, TC-021817 (step 2), TC-021818, TC-021819, TC-021820, TC-021820 (step 2), TC-021821, TC-021821 (step 2), TC-021822, TC-021824, TC-021825, TC-021825 (step 2), TC-021826, TC-021826 (step 2), TC-021827, TC-021828, TC-021834, TC-021835, TC-021835 (step 2), TC-021836, TC-021836 (step 2), TC-021837, TC-021838</td></tr></tbody></table>

</details>

---

## Defect 2: Track 2 data is longer than 37 characters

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

**92 test cases · 148 test data files** (83 positive / 9 negative)<br>**DEV status of these test cases:** `pending_sme` 92 · `needs_client_input` 92 · `requires_review` 92 · `blocked_verification` 92<br>**Example:** **TC-021636**<br>**Test case IDs:** TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701, TC-021763..TC-021775, TC-021777..TC-021790, TC-021819..TC-021822, TC-021824..TC-021828, TC-021839..TC-021840, TC-021842..TC-021844<br>

<details><summary>All 92 test cases (ID - name)</summary>

• **TC-021636** (BR80_TS1_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021638 (BR80_TS1_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021639 (BR80_TS1_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021640 (BR80_TS1_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021642 (BR80_TS1_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021643 (BR80_TS1_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021647 (BR80_TS1_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021648 (BR80_TS1_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021649 (BR80_TS1_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021650 (BR80_TS1_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021651 (BR80_TS1_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021652 (BR80_TS1_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021653 (BR80_TS1_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021654 (BR80_TS1_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021655 (BR80_TS1_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021656 (BR80_TS1_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021657 (BR80_TS1_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021658 (BR80_TS1_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021659 (BR80_TS1_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021660 (BR80_TS1_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021661 (BR80_TS1_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021662 (BR80_TS1_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021663 (BR80_TS1_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021666 (BR80_TS1_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021668 (BR80_TS1_TC25) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021669 (BR80_TS1_TC26) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021670 (BR80_TS1_TC27) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021671 (BR80_TS1_TC28) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021672 (BR80_TS2_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021674 (BR80_TS2_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021675 (BR80_TS2_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021676 (BR80_TS2_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021678 (BR80_TS2_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021679 (BR80_TS2_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021683 (BR80_TS2_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021684 (BR80_TS2_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021685 (BR80_TS2_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021686 (BR80_TS2_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021687 (BR80_TS2_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021688 (BR80_TS2_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021689 (BR80_TS2_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021690 (BR80_TS2_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021691 (BR80_TS2_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021692 (BR80_TS2_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021693 (BR80_TS2_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021694 (BR80_TS2_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021695 (BR80_TS2_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021696 (BR80_TS2_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021698 (BR80_TS2_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021699 (BR80_TS2_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021701 (BR80_TS2_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021763 (BR80_TS5_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021764 (BR80_TS5_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021765 (BR80_TS5_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021766 (BR80_TS5_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021767 (BR80_TS5_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021768 (BR80_TS5_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021769 (BR80_TS5_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021770 (BR80_TS5_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021771 (BR80_TS5_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021772 (BR80_TS5_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021773 (BR80_TS5_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021774 (BR80_TS5_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021775 (BR80_TS5_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021777 (BR80_TS6_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021778 (BR80_TS6_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021779 (BR80_TS6_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021780 (BR80_TS6_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021781 (BR80_TS6_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021782 (BR80_TS6_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021783 (BR80_TS6_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021784 (BR80_TS6_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021785 (BR80_TS6_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021786 (BR80_TS6_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021787 (BR80_TS6_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021788 (BR80_TS6_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021789 (BR80_TS6_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021790 (BR80_TS6_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021819 (BR80_TS9_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021820 (BR80_TS9_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-021821 (BR80_TS9_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021822 (BR80_TS9_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021824 (BR80_TS10_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021825 (BR80_TS10_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021826 (BR80_TS10_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021827 (BR80_TS10_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021828 (BR80_TS10_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021839 (BR80_TS13_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-021840 (BR80_TS13_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021842 (BR80_TS14_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-021843 (BR80_TS14_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021844 (BR80_TS14_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-021636** (BR80_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "449784588363157892220742",
      "CardDiscretionaryBlockData": "848167511512417373361767894610826929422461572059530",  // ❌ ACTUAL "848167511512417373361767894610826929422461572059530" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "047295B233115587C1522460EA0D935F633F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216361",
      "ApprovalNumber": "MIKPDZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2131573428",
      "JobNumber": "7875854959",
      "DriverIdentificationNumber": "6378304355",
      "FleetEmployeeNumber": "8074723899",
      "License": "4409177816",
      "JobID": "818264935187",
      "Department": "993202832060",
      "CustomerData": "425350286034",
      "UserID": "625303288987",
      "VehicleID": "73293787",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `848167511512417373361767894610826929422461572059530` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 148 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>009886022725967235105089496902868190216433840152095</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021825, TC-021825 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>009950333530472344696899125547607358964175348148324</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021656, TC-021656 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>029488480042602459334777058477047662534181382530291</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021781, TC-021781 (step 2), TC-021781 (step 3)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>033386369567882230788572951956553729067222878388998</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021780, TC-021780 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>044714719476140228507624919376820622287892721002574</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021769, TC-021769 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>045398477734608649085112634283578435550373513450306</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021655, TC-021655 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>064602162662221717444553479405720883658617319542511</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021777, TC-021778, TC-021790</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>095674212332288033748120024659089947202063030203495</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021789, TC-021789 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>096495965282296170545798353864763071536205154216651</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021821, TC-021821 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>109635707613399565510670863910318425197420222682687</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021765, TC-021765 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>124749512033680078054294481025202211552799282872997</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021688, TC-021688 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>126034620231024486902357634922809323415179081303601</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-021672, TC-021674, TC-021675, TC-021676, TC-021678, TC-021679, TC-021683, TC-021684, TC-021685, TC-021698, TC-021699, TC-021701</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>129669771245898507340421927652387380197504013403666</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021669</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>154143499690408816102284062919172163465696446050016</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021820, TC-021820 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>162383189803771621760705731728389922916263431804672</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021658, TC-021658 (step 2), TC-021658 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>162932288212789701413350572223471542127583664425144</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021763, TC-021764</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>189006672660790201010832950516732756627212562840768</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021657</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>189882200381345875864502410617173767210451713226913</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021691, TC-021691 (step 2), TC-021691 (step 3)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>203591995582906690266368346823398159007451050693853</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021671</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>234314298025360006198698784039703328637189366433209</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021771, TC-021771 (step 2), TC-021771 (step 3)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>269842154684477268518953094276245169595876383710301</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021788</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>280793169989535625746165600724673047056948544873643</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021842, TC-021844</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341419480914583538200059015373632979688444635287316</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021819</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341796626336035025800590917468029891685079497336652</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021661, TC-021661 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>355944908362260907574159534325900475463338075716835</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021822</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>401531135085495599638776613826554053806911181566607</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021696</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>424194854308645980007094270988158907790953626162470</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021687, TC-021687 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426457594254211327925763377986995597822718123484914</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021826, TC-021826 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426638049121528799172907656484684740541861032183299</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-021693, TC-021693 (step 2), TC-021693 (step 3), TC-021693 (step 4)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>428895234698875572061713026951735567677947626429687</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021824, TC-021828</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>434946342512786330108542012371287601357744449605214</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021662, TC-021662 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>438944938826814113510686664960009360176910631327752</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021787, TC-021787 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>442126307421273663930336031277583227052869262255360</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021692, TC-021692 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>497096716821740988460525135928374404071634213096538</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021783, TC-021783 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>509119702701272888191121529633527608268666788890175</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021686, TC-021686 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>512188397377066670862851368000708991317023793566474</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021690</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>523452625863023768425674587120021612314005827640870</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021654, TC-021654 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>532742661423721691458188485296221593698517332094336</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021694, TC-021694 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>559022282692666087430620071502849060746179398230117</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021689, TC-021689 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>567244624997147533338129300779497623409383552718338</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021774</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>597884537060105567866918731516073612099574791866665</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021772, TC-021772 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>613678778867537929082377513895306902266494660142365</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021773, TC-021773 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>634932377290459392382538812792084174692660643661756</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021695, TC-021695 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>657114965628831519554014607287647940544494407102131</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021843</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>671419839570089842892056129248928985355858910600834</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021784, TC-021784 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>686081797186127034757856928833957545598957322123341</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021770, TC-021770 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>699703741712521761382506691092204342076134523478208</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021768, TC-021768 (step 2), TC-021768 (step 3)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>736749203048782974385356928953323375448678759367881</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021657 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>743593842436748034961748379550446313985421935884419</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021767, TC-021767 (step 2), TC-021767 (step 3)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>770446528942379098716727462879641174903175340005771</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021839</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>771284016132775894241400960269364096129047143165509</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021775, TC-021775 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>809705691989298288370344097878444430840129112610188</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021840</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>835655728886402631720313413159384951193466909989470</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021690 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>848167511512417373361767894610826929422461572059530</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-021636, TC-021638, TC-021639, TC-021640, TC-021642, TC-021643, TC-021647, TC-021648, TC-021649, TC-021650, TC-021651, TC-021652, TC-021666, TC-021668</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>889816213635276175167647263095730842531744613718112</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021670</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>901087962444779982877585760940904447763515946709985</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021659, TC-021659 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>918745690510755354140187900564500348432268807703655</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021663</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>924521964708222658524647682092732338156956233874931</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021779, TC-021779 (step 2)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>933735218367981355811843876469873046838860865588519</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021653, TC-021653 (step 2)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>947070811957917962904029005797988698343007132037739</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021785, TC-021785 (step 2), TC-021785 (step 3)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>948637387025029073199607949596313566512957309898429</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021827</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>961427974290243540285810841523413036227660977735772</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021786, TC-021786 (step 2)</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>970006098992864213776331455552881068992889998353852</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021766, TC-021766 (step 2)</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>979702344354398264768030187724070681720384372475972</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021782, TC-021782 (step 2), TC-021782 (step 3)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>986685425811575190232245335584655720146019885665652</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-021660, TC-021660 (step 2), TC-021660 (step 3), TC-021660 (step 4)</td></tr></tbody></table>

</details>

---

## Defect 3: Approval Number sent on an original purchase request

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

**96 test cases · 100 test data files** (92 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 96 · `needs_client_input` 96 · `requires_review` 96 · `blocked_verification` 96<br>**Example:** **TC-021636**<br>**Test case IDs:** TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021669, TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701..TC-021702, TC-021704..TC-021706, TC-021708..TC-021709, TC-021713..TC-021727, TC-021729..TC-021730, TC-021732..TC-021733, TC-021735..TC-021737, TC-021739..TC-021740, TC-021744..TC-021757, TC-021759..TC-021760, TC-021762<br>

<details><summary>All 96 test cases (ID - name)</summary>

• **TC-021636** (BR80_TS1_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021638 (BR80_TS1_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021639 (BR80_TS1_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021640 (BR80_TS1_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021642 (BR80_TS1_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021643 (BR80_TS1_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021647 (BR80_TS1_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021648 (BR80_TS1_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021649 (BR80_TS1_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021650 (BR80_TS1_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021651 (BR80_TS1_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021652 (BR80_TS1_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021653 (BR80_TS1_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021654 (BR80_TS1_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021655 (BR80_TS1_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021656 (BR80_TS1_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021657 (BR80_TS1_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021658 (BR80_TS1_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021659 (BR80_TS1_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021660 (BR80_TS1_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021661 (BR80_TS1_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021662 (BR80_TS1_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021663 (BR80_TS1_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021666 (BR80_TS1_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021668 (BR80_TS1_TC25) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021669 (BR80_TS1_TC26) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021672 (BR80_TS2_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021674 (BR80_TS2_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021675 (BR80_TS2_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021676 (BR80_TS2_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021678 (BR80_TS2_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021679 (BR80_TS2_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021683 (BR80_TS2_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021684 (BR80_TS2_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021685 (BR80_TS2_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021686 (BR80_TS2_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021687 (BR80_TS2_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021688 (BR80_TS2_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021689 (BR80_TS2_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021690 (BR80_TS2_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021691 (BR80_TS2_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021692 (BR80_TS2_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021693 (BR80_TS2_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021694 (BR80_TS2_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021695 (BR80_TS2_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021696 (BR80_TS2_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021698 (BR80_TS2_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021699 (BR80_TS2_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021701 (BR80_TS2_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021702 (BR80_TS3_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021704 (BR80_TS3_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021705 (BR80_TS3_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021706 (BR80_TS3_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021708 (BR80_TS3_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021709 (BR80_TS3_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021713 (BR80_TS3_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021714 (BR80_TS3_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021715 (BR80_TS3_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021716 (BR80_TS3_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021717 (BR80_TS3_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021718 (BR80_TS3_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021719 (BR80_TS3_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021720 (BR80_TS3_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021721 (BR80_TS3_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021722 (BR80_TS3_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021723 (BR80_TS3_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021724 (BR80_TS3_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021725 (BR80_TS3_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021726 (BR80_TS3_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021727 (BR80_TS3_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021729 (BR80_TS3_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021730 (BR80_TS3_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021732 (BR80_TS3_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021733 (BR80_TS4_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021735 (BR80_TS4_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021736 (BR80_TS4_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021737 (BR80_TS4_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021739 (BR80_TS4_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021740 (BR80_TS4_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021744 (BR80_TS4_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021745 (BR80_TS4_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021746 (BR80_TS4_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021747 (BR80_TS4_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021748 (BR80_TS4_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021749 (BR80_TS4_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021750 (BR80_TS4_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021751 (BR80_TS4_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021752 (BR80_TS4_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021753 (BR80_TS4_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021754 (BR80_TS4_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021755 (BR80_TS4_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021756 (BR80_TS4_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021757 (BR80_TS4_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021759 (BR80_TS4_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021760 (BR80_TS4_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021762 (BR80_TS4_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-021636** (BR80_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "449784588363157892220742",
      "CardDiscretionaryBlockData": "848167511512417373361767894610826929422461572059530",
      "EncryptedPINBlockData": "047295B233115587C1522460EA0D935F633F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216361",
      "ApprovalNumber": "MIKPDZ",  // ❌ ACTUAL "MIKPDZ" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2131573428",
      "JobNumber": "7875854959",
      "DriverIdentificationNumber": "6378304355",
      "FleetEmployeeNumber": "8074723899",
      "License": "4409177816",
      "JobID": "818264935187",
      "Department": "993202832060",
      "CustomerData": "425350286034",
      "UserID": "625303288987",
      "VehicleID": "73293787",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `MIKPDZ` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 100 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>00CHQA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021663</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0SGOR7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021693</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2M2V9N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021686</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2T61HD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021689</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2W0WVH</code></td><td>(not populated on an original Purchase request)</td><td>12</td><td>TC-021733, TC-021735, TC-021736, TC-021737, TC-021739, TC-021740, TC-021744, TC-021745, TC-021746, TC-021759, TC-021760, TC-021762</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2WUG6E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021750</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4E3G03</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021692</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4FPLEH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021691</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4WXH2D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021694</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4XHZW5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021660</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8AB4CV</code></td><td>(not populated on an original Purchase request)</td><td>13</td><td>TC-021702, TC-021704, TC-021705, TC-021706, TC-021708, TC-021709, TC-021713, TC-021714, TC-021715, TC-021716, TC-021729, TC-021730, TC-021732</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8BLNAS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021662</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8RE24D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021722 (step 3)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9Q6XQ6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021723</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9QGYI1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021756</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9SOPLI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021691 (step 3)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AAFZ0J</code></td><td>(not populated on an original Purchase request)</td><td>12</td><td>TC-021672, TC-021674, TC-021675, TC-021676, TC-021678, TC-021679, TC-021683, TC-021684, TC-021685, TC-021698, TC-021699, TC-021701</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B2288V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021754</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C5CNBO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021720</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DZBOQZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021751</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EU8BIK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021688</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EW75YJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021656</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FQ2L09</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021659</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G3ADGR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021687</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GCW6G1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021727</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GED69C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021658</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GM0EWA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021696</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H9WN58</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021657</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HAP9TA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021752</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HBJTMQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021721</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HWATG9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021726</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ICZBMT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021695</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JY3PUG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021749</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LA8RH2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021722</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M7VEXJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021717</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MIKPDZ</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-021636, TC-021638, TC-021639, TC-021640, TC-021642, TC-021643, TC-021647, TC-021648, TC-021649, TC-021650, TC-021651, TC-021652, TC-021666, TC-021668, TC-021669</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OJEMW0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021654</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OO1AY1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021724</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PRPDAG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021658 (step 3)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q9IEOP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021747</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QF1HSP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021718</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SJA1UU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021752 (step 3)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SUFN5D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021753</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T1E8H0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021755</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T9AI8Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021725</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TG2G2T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021655</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U0NKU8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021757</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VIQFTP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021653</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VJFG4R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021719</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VRWRJU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021748</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YKD5V3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021661</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YV3UJ6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021690</td></tr></tbody></table>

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

**36 test cases · 36 test data files** (36 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 36 · `needs_client_input` 36 · `requires_review` 36 · `blocked_verification` 36<br>**Example:** **TC-021661**<br>**Test case IDs:** TC-021661..TC-021663, TC-021694..TC-021696, TC-021725..TC-021727, TC-021755..TC-021757, TC-021772..TC-021774, TC-021786..TC-021788, TC-021800..TC-021802, TC-021814..TC-021816, TC-021821..TC-021822, TC-021826..TC-021827, TC-021831..TC-021832, TC-021836..TC-021837, TC-021840, TC-021843, TC-021846, TC-021849<br>

<details><summary>All 36 test cases (ID - name)</summary>

• **TC-021661** (BR80_TS1_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021662 (BR80_TS1_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021663 (BR80_TS1_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021694 (BR80_TS2_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021695 (BR80_TS2_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021696 (BR80_TS2_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021725 (BR80_TS3_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021726 (BR80_TS3_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021727 (BR80_TS3_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021755 (BR80_TS4_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021756 (BR80_TS4_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021757 (BR80_TS4_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021772 (BR80_TS5_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021773 (BR80_TS5_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021774 (BR80_TS5_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021786 (BR80_TS6_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021787 (BR80_TS6_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021788 (BR80_TS6_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021800 (BR80_TS7_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021801 (BR80_TS7_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021802 (BR80_TS7_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021814 (BR80_TS8_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021815 (BR80_TS8_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021816 (BR80_TS8_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021821 (BR80_TS9_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021822 (BR80_TS9_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021826 (BR80_TS10_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021827 (BR80_TS10_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021831 (BR80_TS11_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021832 (BR80_TS11_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021836 (BR80_TS12_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021837 (BR80_TS12_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021840 (BR80_TS13_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021843 (BR80_TS14_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021846 (BR80_TS15_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021849 (BR80_TS16_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-021661** (BR80_TS1_TC21) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021661.step1.purchase.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021661.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "093151233248611518327232",
      "CardDiscretionaryBlockData": "341796626336035025800590917468029891685079497336652",
      "EncryptedPINBlockData": "2F6D012E5754536F4A4B68CF30EB7E9916C2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216611",
      "ApprovalNumber": "YKD5V3",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7971168413",
      "JobNumber": "0378982860",
      "DriverIdentificationNumber": "1368092655",
      "FleetEmployeeNumber": "5667719085",
      "License": "1190368522",
      "JobID": "103938643677",
      "Department": "014828460304",
      "CustomerData": "395674322450",
      "UserID": "855180145863",
      "VehicleID": "69398529",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-021661.step2.reversal.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021661.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "093151233248611518327232",
      "CardDiscretionaryBlockData": "341796626336035025800590917468029891685079497336652",
      "EncryptedPINBlockData": "D44F3EAB43ACE67DEDD11C52D764FCBE485D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216611",
      "ApprovalNumber": "MKQ6SR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5083990313",
      "JobNumber": "0948427025",
      "DriverIdentificationNumber": "8695109638",
      "FleetEmployeeNumber": "8667759225",
      "License": "4859526313",
      "JobID": "365863378762",
      "Department": "271185000971",
      "CustomerData": "440059744262",
      "UserID": "302417877381",
      "VehicleID": "41967970",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-021661.step3.totals.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021661.step3.totals.json>))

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
      "HardwareVersion": "AE1PN52R",
      "SoftwareVersion": "BRN9IASG",
      "FirmwareVersion": "7PNL62S7",
      "SequenceNumber": "216612",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-021661.step3.totals.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021661.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 36 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>36</td><td>TC-021661 (step 3), TC-021662 (step 3), TC-021663 (step 2), TC-021694 (step 3), TC-021695 (step 3), TC-021696 (step 2), TC-021725 (step 3), TC-021726 (step 3), TC-021727 (step 2), TC-021755 (step 3), TC-021756 (step 3), TC-021757 (step 2), TC-021772 (step 3), TC-021773 (step 3), TC-021774 (step 2), TC-021786 (step 3), TC-021787 (step 3), TC-021788 (step 2), TC-021800 (step 3), TC-021801 (step 3), TC-021802 (step 2), TC-021814 (step 3), TC-021815 (step 3), TC-021816 (step 2), TC-021821 (step 3), TC-021822 (step 2), TC-021826 (step 3), TC-021827 (step 2), TC-021831 (step 3), TC-021832 (step 2), TC-021836 (step 3), TC-021837 (step 2), TC-021840 (step 2), TC-021843 (step 2), TC-021846 (step 2), TC-021849 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 5: Product amounts do not add up to the Standard Message amounts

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 12 · `requires_review` 12 · `blocked_verification` 12<br>**Example:** **TC-021655**<br>**Test case IDs:** TC-021655..TC-021657, TC-021688..TC-021690, TC-021719..TC-021721, TC-021749..TC-021751<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-021655** (BR80_TS1_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021656 (BR80_TS1_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021657 (BR80_TS1_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021688 (BR80_TS2_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021689 (BR80_TS2_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021690 (BR80_TS2_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021719 (BR80_TS3_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021720 (BR80_TS3_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021721 (BR80_TS3_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021749 (BR80_TS4_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021750 (BR80_TS4_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021751 (BR80_TS4_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-021655** (BR80_TS1_TC15) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021655.step1.purchase.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021655.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "853706212609064923128457",
      "CardDiscretionaryBlockData": "045398477734608649085112634283578435550373513450306",
      "EncryptedPINBlockData": "35367B6572F6EF62E27C0DEAFE38FB3F2F67",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216551",
      "ApprovalNumber": "TG2G2T",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "6222685942",
      "JobNumber": "7099577891",
      "DriverIdentificationNumber": "0731413039",
      "FleetEmployeeNumber": "7137788073",
      "License": "1836053655",
      "JobID": "693980956623",
      "Department": "697436134230",
      "CustomerData": "289585160954",
      "UserID": "414203425367",
      "VehicleID": "25531438",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-021655.step2.void.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021655.step2.void.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "164",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "001"
      },
      "AccountNumber": "853706212609064923128457",
      "CardDiscretionaryBlockData": "045398477734608649085112634283578435550373513450306",
      "EncryptedPINBlockData": "E434D8EF7C4176CA2A7834519C0DB69B7E22",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216551",
      "ApprovalNumber": "EZGFJK",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1439770298",
      "JobNumber": "0685554711",
      "DriverIdentificationNumber": "3019260661",
      "FleetEmployeeNumber": "3234538219",
      "License": "7204775267",
      "JobID": "792761010331",
      "Department": "566308057190",
      "CustomerData": "890355815604",
      "UserID": "043863801657",
      "VehicleID": "04309516",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "027",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "2750",
      "ProductAmount": "750"  // ❌ ACTUAL "750" → ✅ EXPECTED: 753  [D-PRD-008]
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-021655.step2.void.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021655.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>12</td><td>TC-021655 (step 2), TC-021656 (step 2), TC-021657 (step 2), TC-021688 (step 2), TC-021689 (step 2), TC-021690 (step 2), TC-021719 (step 2), TC-021720 (step 2), TC-021721 (step 2), TC-021749 (step 2), TC-021750 (step 2), TC-021751 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 6: Variable Information Length is not the 3-digit length of its Variable Information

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4 · `blocked_verification` 4<br>**Example:** **TC-021668**<br>**Test case IDs:** TC-021668, TC-021701, TC-021732, TC-021762<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021668** (BR80_TS1_TC25) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021701 (BR80_TS2_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021732 (BR80_TS3_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021762 (BR80_TS4_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-021668** (BR80_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021668.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021668.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "449784588363157892220742",
      "CardDiscretionaryBlockData": "848167511512417373361767894610826929422461572059530",
      "EncryptedPINBlockData": "047295B233115587C1522460EA0D935F633F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216681",
      "ApprovalNumber": "MIKPDZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2131573428",
      "JobNumber": "7875854959",
      "DriverIdentificationNumber": "6378304355",
      "FleetEmployeeNumber": "8074723899",
      "License": "4409177816",
      "JobID": "818264935187",
      "Department": "993202832060",
      "CustomerData": "425350286034",
      "UserID": "625303288987",
      "VehicleID": "73293787",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
          "VariableInformation": "7471"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-021668.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021668.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-021668, TC-021701, TC-021732, TC-021762</td></tr></tbody></table>

</details>

---

## Defect 7: Transaction type not supported for EBT processing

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

**47 test cases · 0 test data files** (47 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 47 · `needs_client_input` 47 · `requires_review` 47 · `blocked_verification` 47<br>**Example:** **TC-021763**<br>**Test case IDs:** TC-021669..TC-021671, TC-021763..TC-021770, TC-021772..TC-021774, TC-021777..TC-021784, TC-021786..TC-021788, TC-021791..TC-021798, TC-021800..TC-021802, TC-021805..TC-021812, TC-021814..TC-021816<br>

<details><summary>All 47 test cases (ID - name)</summary>

• TC-021669 (BR80_TS1_TC26) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021670 (BR80_TS1_TC27) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021671 (BR80_TS1_TC28) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-021763** (BR80_TS5_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021764 (BR80_TS5_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021765 (BR80_TS5_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021766 (BR80_TS5_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021767 (BR80_TS5_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021768 (BR80_TS5_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021769 (BR80_TS5_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021770 (BR80_TS5_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021772 (BR80_TS5_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021773 (BR80_TS5_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021774 (BR80_TS5_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021777 (BR80_TS6_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021778 (BR80_TS6_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021779 (BR80_TS6_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021780 (BR80_TS6_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021781 (BR80_TS6_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021782 (BR80_TS6_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021783 (BR80_TS6_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021784 (BR80_TS6_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021786 (BR80_TS6_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021787 (BR80_TS6_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021788 (BR80_TS6_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021791 (BR80_TS7_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-021792 (BR80_TS7_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021793 (BR80_TS7_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021794 (BR80_TS7_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021795 (BR80_TS7_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021796 (BR80_TS7_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021797 (BR80_TS7_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021798 (BR80_TS7_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021800 (BR80_TS7_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021801 (BR80_TS7_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021802 (BR80_TS7_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021805 (BR80_TS8_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-021806 (BR80_TS8_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021807 (BR80_TS8_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021808 (BR80_TS8_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021809 (BR80_TS8_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021810 (BR80_TS8_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021811 (BR80_TS8_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021812 (BR80_TS8_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021814 (BR80_TS8_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021815 (BR80_TS8_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021816 (BR80_TS8_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-021763** (BR80_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for EBT processing  [D-PRG-009]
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
    "tier": "ASSERT",
    "page": 403,
    "response_code": "2",
    "note": "Approved-Authorization only"
  }
}
```

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-021763.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021763.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "667531189205453430030498",
      "CardDiscretionaryBlockData": "162932288212789701413350572223471542127583664425144",
      "EncryptedPINBlockData": "1C7263A91B166A8FE97D20C7B5B693053CB9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "217631",
      "ApprovalNumber": "5M2HSO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "6745999622",
      "JobNumber": "1715684107",
      "DriverIdentificationNumber": "0743060169",
      "FleetEmployeeNumber": "9039927644",
      "License": "1862416049",
      "JobID": "063524330680",
      "Department": "477977995274",
      "CustomerData": "593696586407",
      "UserID": "693288704124",
      "VehicleID": "52799340",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/nevada_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 55 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>44</td><td>TC-021763, TC-021764, TC-021765, TC-021766, TC-021767, TC-021768, TC-021769, TC-021770, TC-021772, TC-021773, TC-021774, TC-021777, TC-021778, TC-021779, TC-021780, TC-021781, TC-021782, TC-021783, TC-021784, TC-021786, TC-021787, TC-021788, TC-021791, TC-021792, TC-021793, TC-021794, TC-021795, TC-021796, TC-021797, TC-021798, TC-021800, TC-021801, TC-021802, TC-021805, TC-021806, TC-021807, TC-021808, TC-021809, TC-021810, TC-021811, TC-021812, TC-021814, TC-021815, TC-021816</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-021669</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-021671</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-021670</td></tr><tr><td>5</td><td><code>/tx_legs/1/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>8</td><td>TC-021765, TC-021772, TC-021779, TC-021786, TC-021793, TC-021800, TC-021807, TC-021814</td></tr></tbody></table>

</details>

---

## Defect 8: Fuel product amounts do not add up to the Fuel Purchase Amount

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

**183 test cases · 283 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183<br>**Example:** **TC-021636**<br>**Test case IDs:** TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701..TC-021702, TC-021704..TC-021706, TC-021708..TC-021709, TC-021713..TC-021727, TC-021729..TC-021730, TC-021732..TC-021733, TC-021735..TC-021737, TC-021739..TC-021740, TC-021744..TC-021757, TC-021759..TC-021760, TC-021762..TC-021775, TC-021777..TC-021822, TC-021824..TC-021840, TC-021842..TC-021850<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-021636** (BR80_TS1_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021638 (BR80_TS1_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021639 (BR80_TS1_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021640 (BR80_TS1_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021642 (BR80_TS1_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021643 (BR80_TS1_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021647 (BR80_TS1_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021648 (BR80_TS1_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021649 (BR80_TS1_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021650 (BR80_TS1_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021651 (BR80_TS1_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021652 (BR80_TS1_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021653 (BR80_TS1_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021654 (BR80_TS1_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021655 (BR80_TS1_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021656 (BR80_TS1_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021657 (BR80_TS1_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021658 (BR80_TS1_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021659 (BR80_TS1_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021660 (BR80_TS1_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021661 (BR80_TS1_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021662 (BR80_TS1_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021663 (BR80_TS1_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021666 (BR80_TS1_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021668 (BR80_TS1_TC25) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021669 (BR80_TS1_TC26) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021670 (BR80_TS1_TC27) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021671 (BR80_TS1_TC28) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021672 (BR80_TS2_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021674 (BR80_TS2_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021675 (BR80_TS2_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021676 (BR80_TS2_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021678 (BR80_TS2_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021679 (BR80_TS2_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021683 (BR80_TS2_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021684 (BR80_TS2_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021685 (BR80_TS2_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021686 (BR80_TS2_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021687 (BR80_TS2_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021688 (BR80_TS2_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021689 (BR80_TS2_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021690 (BR80_TS2_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021691 (BR80_TS2_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021692 (BR80_TS2_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021693 (BR80_TS2_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021694 (BR80_TS2_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021695 (BR80_TS2_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021696 (BR80_TS2_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021698 (BR80_TS2_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021699 (BR80_TS2_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021701 (BR80_TS2_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021702 (BR80_TS3_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021704 (BR80_TS3_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021705 (BR80_TS3_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021706 (BR80_TS3_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021708 (BR80_TS3_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021709 (BR80_TS3_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021713 (BR80_TS3_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021714 (BR80_TS3_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021715 (BR80_TS3_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021716 (BR80_TS3_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021717 (BR80_TS3_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021718 (BR80_TS3_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021719 (BR80_TS3_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021720 (BR80_TS3_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021721 (BR80_TS3_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021722 (BR80_TS3_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021723 (BR80_TS3_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021724 (BR80_TS3_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021725 (BR80_TS3_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021726 (BR80_TS3_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021727 (BR80_TS3_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021729 (BR80_TS3_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021730 (BR80_TS3_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021732 (BR80_TS3_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021733 (BR80_TS4_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021735 (BR80_TS4_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021736 (BR80_TS4_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021737 (BR80_TS4_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021739 (BR80_TS4_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021740 (BR80_TS4_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021744 (BR80_TS4_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021745 (BR80_TS4_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021746 (BR80_TS4_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021747 (BR80_TS4_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021748 (BR80_TS4_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021749 (BR80_TS4_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021750 (BR80_TS4_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021751 (BR80_TS4_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021752 (BR80_TS4_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021753 (BR80_TS4_TC16) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021754 (BR80_TS4_TC17) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021755 (BR80_TS4_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021756 (BR80_TS4_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021757 (BR80_TS4_TC20) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021759 (BR80_TS4_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021760 (BR80_TS4_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021762 (BR80_TS4_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021763 (BR80_TS5_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021764 (BR80_TS5_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021765 (BR80_TS5_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021766 (BR80_TS5_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021767 (BR80_TS5_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021768 (BR80_TS5_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021769 (BR80_TS5_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021770 (BR80_TS5_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021771 (BR80_TS5_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021772 (BR80_TS5_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021773 (BR80_TS5_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021774 (BR80_TS5_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021775 (BR80_TS5_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021777 (BR80_TS6_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021778 (BR80_TS6_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021779 (BR80_TS6_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021780 (BR80_TS6_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021781 (BR80_TS6_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021782 (BR80_TS6_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021783 (BR80_TS6_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021784 (BR80_TS6_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021785 (BR80_TS6_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021786 (BR80_TS6_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021787 (BR80_TS6_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021788 (BR80_TS6_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021789 (BR80_TS6_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021790 (BR80_TS6_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021791 (BR80_TS7_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-021792 (BR80_TS7_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021793 (BR80_TS7_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021794 (BR80_TS7_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021795 (BR80_TS7_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021796 (BR80_TS7_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021797 (BR80_TS7_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021798 (BR80_TS7_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021799 (BR80_TS7_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021800 (BR80_TS7_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021801 (BR80_TS7_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021802 (BR80_TS7_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021803 (BR80_TS7_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021804 (BR80_TS7_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021805 (BR80_TS8_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-021806 (BR80_TS8_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021807 (BR80_TS8_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021808 (BR80_TS8_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021809 (BR80_TS8_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021810 (BR80_TS8_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021811 (BR80_TS8_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021812 (BR80_TS8_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021813 (BR80_TS8_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021814 (BR80_TS8_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021815 (BR80_TS8_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021816 (BR80_TS8_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021817 (BR80_TS8_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021818 (BR80_TS8_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021819 (BR80_TS9_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021820 (BR80_TS9_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-021821 (BR80_TS9_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021822 (BR80_TS9_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021824 (BR80_TS10_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021825 (BR80_TS10_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021826 (BR80_TS10_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021827 (BR80_TS10_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021828 (BR80_TS10_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021829 (BR80_TS11_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021830 (BR80_TS11_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021831 (BR80_TS11_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021832 (BR80_TS11_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021833 (BR80_TS11_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021834 (BR80_TS12_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021835 (BR80_TS12_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021836 (BR80_TS12_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021837 (BR80_TS12_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021838 (BR80_TS12_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021839 (BR80_TS13_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-021840 (BR80_TS13_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021842 (BR80_TS14_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-021843 (BR80_TS14_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021844 (BR80_TS14_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021845 (BR80_TS15_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-021846 (BR80_TS15_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021847 (BR80_TS15_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021848 (BR80_TS16_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-021849 (BR80_TS16_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021850 (BR80_TS16_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-021636** (BR80_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "449784588363157892220742",
      "CardDiscretionaryBlockData": "848167511512417373361767894610826929422461572059530",
      "EncryptedPINBlockData": "047295B233115587C1522460EA0D935F633F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216361",
      "ApprovalNumber": "MIKPDZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2131573428",
      "JobNumber": "7875854959",
      "DriverIdentificationNumber": "6378304355",
      "FleetEmployeeNumber": "8074723899",
      "License": "4409177816",
      "JobID": "818264935187",
      "Department": "993202832060",
      "CustomerData": "425350286034",
      "UserID": "625303288987",
      "VehicleID": "73293787",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"  // ❌ ACTUAL "1503" → ✅ EXPECTED: 1  [D-PRD-009]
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-021636.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021636.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 283 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>264</td><td>TC-021636, TC-021638, TC-021639, TC-021640, TC-021642, TC-021643, TC-021647, TC-021648, TC-021649, TC-021650, TC-021651, TC-021652, TC-021653, TC-021653 (step 2), TC-021654, TC-021654 (step 2), TC-021655, TC-021656, TC-021657, TC-021658, TC-021658 (step 2), TC-021658 (step 3), TC-021659, TC-021659 (step 2), TC-021660, TC-021660 (step 2), TC-021660 (step 3), TC-021660 (step 4), TC-021661, TC-021661 (step 2), TC-021662, TC-021662 (step 2), TC-021663, TC-021666, TC-021668, TC-021669, TC-021670, TC-021671, TC-021672, TC-021674, TC-021675, TC-021676, TC-021678, TC-021679, TC-021683, TC-021684, TC-021685, TC-021686, TC-021686 (step 2), TC-021687, TC-021687 (step 2), TC-021688, TC-021689, TC-021690, TC-021691, TC-021691 (step 2), TC-021691 (step 3), TC-021692, TC-021692 (step 2), TC-021693, TC-021693 (step 2), TC-021693 (step 3), TC-021693 (step 4), TC-021694, TC-021694 (step 2), TC-021695, TC-021695 (step 2), TC-021696, TC-021698, TC-021699, TC-021701, TC-021702, TC-021704, TC-021705, TC-021706, TC-021708, TC-021709, TC-021713, TC-021714, TC-021715, TC-021716, TC-021717, TC-021717 (step 2), TC-021718, TC-021718 (step 2), TC-021719, TC-021720, TC-021721, TC-021722, TC-021722 (step 2), TC-021722 (step 3), TC-021723, TC-021723 (step 2), TC-021724, TC-021724 (step 2), TC-021724 (step 3), TC-021724 (step 4), TC-021725, TC-021725 (step 2), TC-021726, TC-021726 (step 2), TC-021727, TC-021729, TC-021730, TC-021732, TC-021733, TC-021735, TC-021736, TC-021737, TC-021739, TC-021740, TC-021744, TC-021745, TC-021746, TC-021747, TC-021747 (step 2), TC-021748, TC-021748 (step 2), TC-021749, TC-021750, TC-021751, TC-021752, TC-021752 (step 2), TC-021752 (step 3), TC-021753, TC-021753 (step 2), TC-021754, TC-021754 (step 2), TC-021754 (step 3), TC-021754 (step 4), TC-021755, TC-021755 (step 2), TC-021756, TC-021756 (step 2), TC-021757, TC-021759, TC-021760, TC-021762, TC-021763, TC-021764, TC-021765, TC-021765 (step 2), TC-021766, TC-021766 (step 2), TC-021767, TC-021767 (step 2), TC-021767 (step 3), TC-021768, TC-021768 (step 2), TC-021768 (step 3), TC-021769, TC-021770, TC-021771, TC-021771 (step 2), TC-021771 (step 3), TC-021772, TC-021772 (step 2), TC-021773, TC-021773 (step 2), TC-021774, TC-021775, TC-021775 (step 2), TC-021777, TC-021778, TC-021779, TC-021779 (step 2), TC-021780, TC-021780 (step 2), TC-021781, TC-021781 (step 2), TC-021781 (step 3), TC-021782, TC-021782 (step 2), TC-021782 (step 3), TC-021783, TC-021784, TC-021785, TC-021785 (step 2), TC-021785 (step 3), TC-021786, TC-021786 (step 2), TC-021787, TC-021787 (step 2), TC-021788, TC-021789, TC-021789 (step 2), TC-021790, TC-021791, TC-021792, TC-021793, TC-021793 (step 2), TC-021794, TC-021794 (step 2), TC-021795, TC-021795 (step 2), TC-021795 (step 3), TC-021796, TC-021796 (step 2), TC-021796 (step 3), TC-021797, TC-021798, TC-021799, TC-021799 (step 2), TC-021799 (step 3), TC-021800, TC-021800 (step 2), TC-021801, TC-021801 (step 2), TC-021802, TC-021803, TC-021803 (step 2), TC-021804, TC-021805, TC-021806, TC-021807, TC-021807 (step 2), TC-021808, TC-021808 (step 2), TC-021809, TC-021809 (step 2), TC-021809 (step 3), TC-021810, TC-021810 (step 2), TC-021810 (step 3), TC-021811, TC-021812, TC-021813, TC-021813 (step 2), TC-021813 (step 3), TC-021814, TC-021814 (step 2), TC-021815, TC-021815 (step 2), TC-021816, TC-021817, TC-021817 (step 2), TC-021818, TC-021819, TC-021820, TC-021820 (step 2), TC-021821, TC-021821 (step 2), TC-021822, TC-021824, TC-021825, TC-021825 (step 2), TC-021826, TC-021826 (step 2), TC-021827, TC-021828, TC-021829, TC-021830, TC-021830 (step 2), TC-021831, TC-021831 (step 2), TC-021832, TC-021833, TC-021834, TC-021835, TC-021835 (step 2), TC-021836, TC-021836 (step 2), TC-021837, TC-021838</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-021769 (step 2), TC-021783 (step 2), TC-021797 (step 2), TC-021811 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>4</code></td><td>1</td><td>11</td><td>TC-021839, TC-021840, TC-021842, TC-021843, TC-021844, TC-021845, TC-021846, TC-021847, TC-021848, TC-021849, TC-021850</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-021770 (step 2), TC-021784 (step 2), TC-021798 (step 2), TC-021812 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 9: Local Date and Local Time sent on a transaction that does not carry it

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

**100 test cases · 128 test data files** (83 positive / 17 negative)<br>**DEV status of these test cases:** `pending_sme` 100 · `needs_client_input` 100 · `requires_review` 100 · `blocked_verification` 100<br>**Example:** **TC-021763**<br>**Test case IDs:** TC-021653, TC-021655, TC-021661, TC-021669..TC-021671, TC-021686, TC-021688, TC-021694, TC-021717, TC-021719, TC-021725, TC-021747, TC-021749, TC-021755, TC-021763..TC-021775, TC-021777..TC-021822, TC-021824..TC-021840, TC-021842..TC-021850<br>

<details><summary>All 100 test cases (ID - name)</summary>

• TC-021653 (BR80_TS1_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021655 (BR80_TS1_TC15) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021661 (BR80_TS1_TC21) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021669 (BR80_TS1_TC26) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021670 (BR80_TS1_TC27) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021671 (BR80_TS1_TC28) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021686 (BR80_TS2_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021688 (BR80_TS2_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021694 (BR80_TS2_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021717 (BR80_TS3_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021719 (BR80_TS3_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021725 (BR80_TS3_TC19) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021747 (BR80_TS4_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021749 (BR80_TS4_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021755 (BR80_TS4_TC18) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-021763** (BR80_TS5_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021764 (BR80_TS5_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021765 (BR80_TS5_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021766 (BR80_TS5_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021767 (BR80_TS5_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021768 (BR80_TS5_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021769 (BR80_TS5_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021770 (BR80_TS5_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021771 (BR80_TS5_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021772 (BR80_TS5_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021773 (BR80_TS5_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021774 (BR80_TS5_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021775 (BR80_TS5_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021777 (BR80_TS6_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021778 (BR80_TS6_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021779 (BR80_TS6_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021780 (BR80_TS6_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021781 (BR80_TS6_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021782 (BR80_TS6_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021783 (BR80_TS6_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021784 (BR80_TS6_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021785 (BR80_TS6_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021786 (BR80_TS6_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021787 (BR80_TS6_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021788 (BR80_TS6_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021789 (BR80_TS6_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021790 (BR80_TS6_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021791 (BR80_TS7_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-021792 (BR80_TS7_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021793 (BR80_TS7_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021794 (BR80_TS7_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021795 (BR80_TS7_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021796 (BR80_TS7_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021797 (BR80_TS7_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021798 (BR80_TS7_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021799 (BR80_TS7_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021800 (BR80_TS7_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021801 (BR80_TS7_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021802 (BR80_TS7_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021803 (BR80_TS7_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021804 (BR80_TS7_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021805 (BR80_TS8_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-021806 (BR80_TS8_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021807 (BR80_TS8_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021808 (BR80_TS8_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021809 (BR80_TS8_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021810 (BR80_TS8_TC6) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021811 (BR80_TS8_TC7) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021812 (BR80_TS8_TC8) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021813 (BR80_TS8_TC9) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-021814 (BR80_TS8_TC10) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021815 (BR80_TS8_TC11) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021816 (BR80_TS8_TC12) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021817 (BR80_TS8_TC13) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021818 (BR80_TS8_TC14) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-021819 (BR80_TS9_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021820 (BR80_TS9_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-021821 (BR80_TS9_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021822 (BR80_TS9_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021824 (BR80_TS10_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021825 (BR80_TS10_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021826 (BR80_TS10_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021827 (BR80_TS10_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021828 (BR80_TS10_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021829 (BR80_TS11_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021830 (BR80_TS11_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021831 (BR80_TS11_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021832 (BR80_TS11_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021833 (BR80_TS11_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021834 (BR80_TS12_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021835 (BR80_TS12_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021836 (BR80_TS12_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021837 (BR80_TS12_TC4) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021838 (BR80_TS12_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021839 (BR80_TS13_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-021840 (BR80_TS13_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021842 (BR80_TS14_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-021843 (BR80_TS14_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021844 (BR80_TS14_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021845 (BR80_TS15_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-021846 (BR80_TS15_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021847 (BR80_TS15_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021848 (BR80_TS16_TC1) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-021849 (BR80_TS16_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021850 (BR80_TS16_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-021763** (BR80_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-021763.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021763.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "667531189205453430030498",
      "CardDiscretionaryBlockData": "162932288212789701413350572223471542127583664425144",
      "EncryptedPINBlockData": "1C7263A91B166A8FE97D20C7B5B693053CB9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "217631",
      "ApprovalNumber": "5M2HSO",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "6745999622",
      "JobNumber": "1715684107",
      "DriverIdentificationNumber": "0743060169",
      "FleetEmployeeNumber": "9039927644",
      "License": "1862416049",
      "JobID": "063524330680",
      "Department": "477977995274",
      "CustomerData": "593696586407",
      "UserID": "693288704124",
      "VehicleID": "52799340",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-021763.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021763.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 128 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>128</td><td>TC-021653 (step 2), TC-021655 (step 2), TC-021661 (step 2), TC-021669, TC-021670, TC-021671, TC-021686 (step 2), TC-021688 (step 2), TC-021694 (step 2), TC-021717 (step 2), TC-021719 (step 2), TC-021725 (step 2), TC-021747 (step 2), TC-021749 (step 2), TC-021755 (step 2), TC-021763, TC-021764, TC-021765, TC-021765 (step 2), TC-021766, TC-021767, TC-021767 (step 3), TC-021768, TC-021769, TC-021770, TC-021771, TC-021771 (step 2), TC-021771 (step 3), TC-021772, TC-021772 (step 2), TC-021773, TC-021774, TC-021775, TC-021777, TC-021778, TC-021779, TC-021779 (step 2), TC-021780, TC-021781, TC-021781 (step 3), TC-021782, TC-021783, TC-021784, TC-021785, TC-021785 (step 2), TC-021785 (step 3), TC-021786, TC-021786 (step 2), TC-021787, TC-021788, TC-021789, TC-021790, TC-021791, TC-021792, TC-021793, TC-021793 (step 2), TC-021794, TC-021795, TC-021795 (step 3), TC-021796, TC-021797, TC-021798, TC-021799, TC-021799 (step 2), TC-021799 (step 3), TC-021800, TC-021800 (step 2), TC-021801, TC-021802, TC-021803, TC-021804, TC-021805, TC-021806, TC-021807, TC-021807 (step 2), TC-021808, TC-021809, TC-021809 (step 3), TC-021810, TC-021811, TC-021812, TC-021813, TC-021813 (step 2), TC-021813 (step 3), TC-021814, TC-021814 (step 2), TC-021815, TC-021816, TC-021817, TC-021818, TC-021819, TC-021820, TC-021820 (step 2), TC-021821, TC-021821 (step 2), TC-021822, TC-021824, TC-021825, TC-021825 (step 2), TC-021826, TC-021826 (step 2), TC-021827, TC-021828, TC-021829, TC-021830, TC-021830 (step 2), TC-021831, TC-021831 (step 2), TC-021832, TC-021833, TC-021834, TC-021835, TC-021835 (step 2), TC-021836, TC-021836 (step 2), TC-021837, TC-021838, TC-021839, TC-021840, TC-021842, TC-021843, TC-021844, TC-021845, TC-021846, TC-021847, TC-021848, TC-021849, TC-021850</td></tr></tbody></table>

</details>

---

## Defect 10: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4 · `blocked_verification` 4<br>**Example:** **TC-021642**<br>**Test case IDs:** TC-021642, TC-021678, TC-021708, TC-021739<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021642** (BR80_TS1_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021678 (BR80_TS2_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021708 (BR80_TS3_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021739 (BR80_TS4_TC5) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-021642** (BR80_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021642.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021642.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "449784588363157892220742",
      "CardDiscretionaryBlockData": "848167511512417373361767894610826929422461572059530",
      "EncryptedPINBlockData": "047295B233115587C1522460EA0D935F633F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216421",
      "ApprovalNumber": "MIKPDZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2131573428",
      "JobNumber": "7875854959",
      "DriverIdentificationNumber": "6378304355",
      "FleetEmployeeNumber": "8074723899",
      "License": "4409177816",
      "JobID": "818264935187",
      "Department": "993202832060",
      "CustomerData": "425350286034",
      "UserID": "625303288987",
      "VehicleID": "73293787",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
          "VariableInformation": "04984608"  // ❌ ACTUAL "04984608" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `04984608` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '04984608' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-021642.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021642.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>04984608</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021642</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>47922145</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021678</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>70922940</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021708</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>82795600</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021739</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4 · `blocked_verification` 4<br>**Example:** **TC-021666**<br>**Test case IDs:** TC-021666, TC-021699, TC-021730, TC-021760<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021666** (BR80_TS1_TC24) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021699 (BR80_TS2_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021730 (BR80_TS3_TC23) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021760 (BR80_TS4_TC22) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-021666** (BR80_TS1_TC24) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021666.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021666.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "001"
      },
      "AccountNumber": "449784588363157892220742",
      "CardDiscretionaryBlockData": "848167511512417373361767894610826929422461572059530",
      "EncryptedPINBlockData": "047295B233115587C1522460EA0D935F633F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "216661",
      "ApprovalNumber": "MIKPDZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2131573428",
      "JobNumber": "7875854959",
      "DriverIdentificationNumber": "6378304355",
      "FleetEmployeeNumber": "8074723899",
      "License": "4409177816",
      "JobID": "818264935187",
      "Department": "993202832060",
      "CustomerData": "425350286034",
      "UserID": "625303288987",
      "VehicleID": "73293787",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-021666.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021666.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-021666, TC-021699, TC-021730, TC-021760</td></tr></tbody></table>

</details>

---

## Defect 12: Step message label does not match the transaction actually sent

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8 · `blocked_verification` 8<br>**Example:** **TC-021820**<br>**Test case IDs:** TC-021820..TC-021821, TC-021825..TC-021826, TC-021830..TC-021831, TC-021835..TC-021836<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-021820** (BR80_TS9_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-021821 (BR80_TS9_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021825 (BR80_TS10_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021826 (BR80_TS10_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021830 (BR80_TS11_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021831 (BR80_TS11_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021835 (BR80_TS12_TC2) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-021836 (BR80_TS12_TC3) - BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-021820** (BR80_TS9_TC2) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Nevada EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-021820.step1.return.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021820.step1.return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "001"
      },
      "AccountNumber": "515973582535987565877870",
      "CardDiscretionaryBlockData": "154143499690408816102284062919172163465696446050016",
      "EncryptedPINBlockData": "16119B0AE3287CA9DFE87A1E0909EE50FDB9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218201",
      "ApprovalNumber": "CARPAM",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5378634876",
      "JobNumber": "0031221108",
      "DriverIdentificationNumber": "9567147517",
      "FleetEmployeeNumber": "2426630066",
      "License": "0032389403",
      "JobID": "469972791745",
      "Department": "882826795128",
      "CustomerData": "902603464250",
      "UserID": "186286203423",
      "VehicleID": "71987229",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-021820.step2.void-return.json](<../../../Full-run-11_Dec/nevada_ebt/test_data/TD-TC-021820.step2.void-return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "U",
        "CardType": "001"
      },
      "AccountNumber": "515973582535987565877870",
      "CardDiscretionaryBlockData": "154143499690408816102284062919172163465696446050016",
      "EncryptedPINBlockData": "BF8C178D724E3BFF0D06F8ECFFD8A4EBB18F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218201",
      "ApprovalNumber": "VJTS80",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1464470513",
      "JobNumber": "0583325387",
      "DriverIdentificationNumber": "1839912939",
      "FleetEmployeeNumber": "1380948772",
      "License": "8026017621",
      "JobID": "719323116227",
      "Department": "846064592557",
      "CustomerData": "988381749271",
      "UserID": "526872342604",
      "VehicleID": "90658803",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/nevada_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-021820 (step 2), TC-021821 (step 2), TC-021825 (step 2), TC-021826 (step 2), TC-021830 (step 2), TC-021831 (step 2), TC-021835 (step 2), TC-021836 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 19 candidate(s) not reported: intended violation of a negative test class<br>• 12 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011639Z` · 2026-12-13 01:16 UTC
