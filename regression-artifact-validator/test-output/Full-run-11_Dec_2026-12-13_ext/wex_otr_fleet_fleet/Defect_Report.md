# Full-run-11_Dec - wex_otr_fleet_fleet (BR85 BUYPASS ATL105 WEX OTR Fleet Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/wex_otr_fleet_fleet](<../../../Full-run-11_Dec/wex_otr_fleet_fleet>) - BR `wex_otr_fleet_fleet` (BR85 BUYPASS ATL105 WEX OTR Fleet Fleet, build `full-atl105-0348529f46`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

190 TCs (169 positive / 21 negative; 89 multi-step) · 311 test data files · 88 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 190; **status_reasons:** `pending_sme` 190 · `needs_client_input` 190 · `requires_review` 184 (of 190 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 188 of these test cases (status_reasons: `pending_sme` 188 · `needs_client_input` 188 · `requires_review` 184).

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

Rules on 100%: 311/311 test data files and 190/190 test cases evaluated by 142 rules; AI review: 31/31 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**15 defects** (13 test data · 2 test design · 0 BR / scenario) in 188 test cases and 309 test data files; High 8 · Medium 6 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>184</td><td>281</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>98</td><td>147</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>109</td><td>113</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>24</td><td>24</td></tr>
<tr><td>5</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-LIF-013</code> Follow-up references an original transaction of the wrong type</td><td>Test design defect</td><td>High</td><td>8</td><td>0</td></tr>
<tr><td>9</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>184</td><td>269</td></tr>
<tr><td>10</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>88</td><td>101</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>13</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>14</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>15</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**184 test cases · 281 test data files** (169 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 184 · `needs_client_input` 184 · `requires_review` 184<br>**Example:** **TC-022774**<br>**Test case IDs:** TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856..TC-022858, TC-022860..TC-022863, TC-022865..TC-022866, TC-022872..TC-022875, TC-022878..TC-022889, TC-022892..TC-022893, TC-022895..TC-022897, TC-022899..TC-022902, TC-022904..TC-022905, TC-022910..TC-022913, TC-022916..TC-022927, TC-022930..TC-022931, TC-022933..TC-022943, TC-022945, TC-022947..TC-022968, TC-022970..TC-022988, TC-022990..TC-023008<br>

<details><summary>All 184 test cases (ID - name)</summary>

• **TC-022774** (BR85_TS1_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-022775 (BR85_TS1_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-022777 (BR85_TS1_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-022778 (BR85_TS1_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-022779 (BR85_TS1_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-022780 (BR85_TS1_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-022782 (BR85_TS1_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022783 (BR85_TS1_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-022789 (BR85_TS1_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-022790 (BR85_TS1_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-022791 (BR85_TS1_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-022792 (BR85_TS1_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-022793 (BR85_TS1_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-022796 (BR85_TS1_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-022797 (BR85_TS1_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-022798 (BR85_TS1_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022799 (BR85_TS1_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-022800 (BR85_TS1_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022801 (BR85_TS1_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022802 (BR85_TS1_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022803 (BR85_TS1_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-022804 (BR85_TS1_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-022805 (BR85_TS1_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-022806 (BR85_TS1_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022807 (BR85_TS1_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022808 (BR85_TS1_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022812 (BR85_TS1_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022814 (BR85_TS1_TC28) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022815 (BR85_TS1_TC29) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022816 (BR85_TS1_TC30) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022817 (BR85_TS1_TC31) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022818 (BR85_TS1_TC32) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-022819 (BR85_TS1_TC33) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-022820 (BR85_TS2_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022821 (BR85_TS2_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022823 (BR85_TS2_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022824 (BR85_TS2_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022825 (BR85_TS2_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022826 (BR85_TS2_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022828 (BR85_TS2_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022829 (BR85_TS2_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022834 (BR85_TS2_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022835 (BR85_TS2_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022836 (BR85_TS2_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022837 (BR85_TS2_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022840 (BR85_TS2_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022841 (BR85_TS2_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022842 (BR85_TS2_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022843 (BR85_TS2_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022844 (BR85_TS2_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022845 (BR85_TS2_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022846 (BR85_TS2_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022847 (BR85_TS2_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022848 (BR85_TS2_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022849 (BR85_TS2_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022850 (BR85_TS2_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022853 (BR85_TS2_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022854 (BR85_TS2_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022856 (BR85_TS2_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022857 (BR85_TS3_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022858 (BR85_TS3_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022860 (BR85_TS3_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022861 (BR85_TS3_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022862 (BR85_TS3_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022863 (BR85_TS3_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022865 (BR85_TS3_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022866 (BR85_TS3_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022872 (BR85_TS3_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022873 (BR85_TS3_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022874 (BR85_TS3_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022875 (BR85_TS3_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022878 (BR85_TS3_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-022879 (BR85_TS3_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022880 (BR85_TS3_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022881 (BR85_TS3_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022882 (BR85_TS3_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022883 (BR85_TS3_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022884 (BR85_TS3_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022885 (BR85_TS3_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022886 (BR85_TS3_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022887 (BR85_TS3_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022888 (BR85_TS3_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022889 (BR85_TS3_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022892 (BR85_TS3_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022893 (BR85_TS3_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022895 (BR85_TS3_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022896 (BR85_TS4_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022897 (BR85_TS4_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022899 (BR85_TS4_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022900 (BR85_TS4_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022901 (BR85_TS4_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022902 (BR85_TS4_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022904 (BR85_TS4_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022905 (BR85_TS4_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022910 (BR85_TS4_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022911 (BR85_TS4_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022912 (BR85_TS4_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022913 (BR85_TS4_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022916 (BR85_TS4_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-022917 (BR85_TS4_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022918 (BR85_TS4_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022919 (BR85_TS4_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022920 (BR85_TS4_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022921 (BR85_TS4_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022922 (BR85_TS4_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022923 (BR85_TS4_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022924 (BR85_TS4_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022925 (BR85_TS4_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022926 (BR85_TS4_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022927 (BR85_TS4_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022930 (BR85_TS4_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022931 (BR85_TS4_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022933 (BR85_TS4_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022934 (BR85_TS5_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-022935 (BR85_TS5_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-022936 (BR85_TS5_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-022937 (BR85_TS5_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-022938 (BR85_TS5_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022939 (BR85_TS5_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022940 (BR85_TS5_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-022941 (BR85_TS5_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-022942 (BR85_TS5_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022943 (BR85_TS5_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-022945 (BR85_TS5_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-022947 (BR85_TS6_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022948 (BR85_TS6_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022949 (BR85_TS6_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022950 (BR85_TS6_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022951 (BR85_TS6_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022952 (BR85_TS6_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022953 (BR85_TS6_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022954 (BR85_TS6_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022955 (BR85_TS6_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022956 (BR85_TS6_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022957 (BR85_TS6_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022958 (BR85_TS6_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022959 (BR85_TS7_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022960 (BR85_TS7_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022961 (BR85_TS7_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022962 (BR85_TS7_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022963 (BR85_TS7_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022964 (BR85_TS7_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022965 (BR85_TS7_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022966 (BR85_TS7_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022967 (BR85_TS7_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022968 (BR85_TS7_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022970 (BR85_TS7_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022971 (BR85_TS7_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022972 (BR85_TS8_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022973 (BR85_TS8_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022974 (BR85_TS8_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022975 (BR85_TS8_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022976 (BR85_TS8_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022977 (BR85_TS8_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022978 (BR85_TS8_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022979 (BR85_TS8_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022980 (BR85_TS8_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022981 (BR85_TS8_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022982 (BR85_TS8_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022983 (BR85_TS8_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022984 (BR85_TS9_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022985 (BR85_TS9_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-022986 (BR85_TS9_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-022987 (BR85_TS9_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-022988 (BR85_TS9_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022990 (BR85_TS9_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-022991 (BR85_TS10_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022992 (BR85_TS10_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022993 (BR85_TS10_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-022994 (BR85_TS10_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-022995 (BR85_TS10_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022996 (BR85_TS10_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022997 (BR85_TS11_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022998 (BR85_TS11_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022999 (BR85_TS11_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023000 (BR85_TS11_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-023001 (BR85_TS11_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023002 (BR85_TS11_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023003 (BR85_TS12_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023004 (BR85_TS12_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-023005 (BR85_TS12_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023006 (BR85_TS12_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-023007 (BR85_TS12_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023008 (BR85_TS12_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-022774** (BR85_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "227741",
      "ApprovalNumber": "KM6KXH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 281 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-022883 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-022881 (step 2), TC-022882 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>66</td><td>TC-022857, TC-022858, TC-022860, TC-022861, TC-022862, TC-022863, TC-022865, TC-022866, TC-022872, TC-022873, TC-022874, TC-022875, TC-022878, TC-022879, TC-022879 (step 2), TC-022880, TC-022880 (step 2), TC-022881, TC-022882, TC-022883, TC-022884, TC-022884 (step 2), TC-022884 (step 3), TC-022885, TC-022885 (step 2), TC-022886, TC-022886 (step 2), TC-022886 (step 3), TC-022886 (step 4), TC-022887, TC-022887 (step 2), TC-022888, TC-022888 (step 2), TC-022889, TC-022892, TC-022893, TC-022895, TC-022959, TC-022960, TC-022961, TC-022962, TC-022962 (step 2), TC-022963, TC-022963 (step 2), TC-022963 (step 3), TC-022964, TC-022964 (step 2), TC-022964 (step 3), TC-022965, TC-022965 (step 2), TC-022966, TC-022966 (step 2), TC-022967, TC-022967 (step 2), TC-022968, TC-022970, TC-022970 (step 2), TC-022971, TC-022997, TC-022998, TC-022999, TC-022999 (step 2), TC-023000, TC-023000 (step 2), TC-023001, TC-023002</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-022802 (step 2), TC-022844 (step 2), TC-022921 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-022800 (step 2), TC-022801 (step 2), TC-022842 (step 2), TC-022843 (step 2), TC-022919 (step 2), TC-022920 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>203</td><td>TC-022774, TC-022775, TC-022777, TC-022778, TC-022779, TC-022780, TC-022782, TC-022783, TC-022789, TC-022790, TC-022791, TC-022792, TC-022793, TC-022796, TC-022797, TC-022798, TC-022798 (step 2), TC-022799, TC-022799 (step 2), TC-022800, TC-022801, TC-022802, TC-022803, TC-022803 (step 2), TC-022803 (step 3), TC-022804, TC-022804 (step 2), TC-022805, TC-022805 (step 2), TC-022805 (step 3), TC-022805 (step 4), TC-022806, TC-022806 (step 2), TC-022807, TC-022807 (step 2), TC-022808, TC-022812, TC-022814, TC-022815, TC-022816, TC-022817, TC-022818, TC-022819, TC-022820, TC-022821, TC-022823, TC-022824, TC-022825, TC-022826, TC-022828, TC-022829, TC-022834, TC-022835, TC-022836, TC-022837, TC-022840, TC-022840 (step 2), TC-022841, TC-022841 (step 2), TC-022842, TC-022843, TC-022844, TC-022845, TC-022845 (step 2), TC-022845 (step 3), TC-022846, TC-022846 (step 2), TC-022847, TC-022847 (step 2), TC-022847 (step 3), TC-022847 (step 4), TC-022848, TC-022848 (step 2), TC-022849, TC-022849 (step 2), TC-022850, TC-022853, TC-022854, TC-022856, TC-022896, TC-022897, TC-022899, TC-022900, TC-022901, TC-022902, TC-022904, TC-022905, TC-022910, TC-022911, TC-022912, TC-022913, TC-022916, TC-022917, TC-022917 (step 2), TC-022918, TC-022918 (step 2), TC-022919, TC-022920, TC-022921, TC-022922, TC-022922 (step 2), TC-022922 (step 3), TC-022923, TC-022923 (step 2), TC-022924, TC-022924 (step 2), TC-022924 (step 3), TC-022924 (step 4), TC-022925, TC-022925 (step 2), TC-022926, TC-022926 (step 2), TC-022927, TC-022930, TC-022931, TC-022933, TC-022934, TC-022935, TC-022936, TC-022937, TC-022937 (step 2), TC-022938, TC-022938 (step 2), TC-022938 (step 3), TC-022939, TC-022939 (step 2), TC-022939 (step 3), TC-022940, TC-022940 (step 2), TC-022941, TC-022941 (step 2), TC-022942, TC-022942 (step 2), TC-022943, TC-022945, TC-022945 (step 2), TC-022947, TC-022948, TC-022949, TC-022950, TC-022950 (step 2), TC-022951, TC-022951 (step 2), TC-022951 (step 3), TC-022952, TC-022952 (step 2), TC-022952 (step 3), TC-022953, TC-022953 (step 2), TC-022954, TC-022954 (step 2), TC-022955, TC-022955 (step 2), TC-022956, TC-022957, TC-022957 (step 2), TC-022958, TC-022972, TC-022973, TC-022974, TC-022975, TC-022975 (step 2), TC-022976, TC-022976 (step 2), TC-022976 (step 3), TC-022977, TC-022977 (step 2), TC-022977 (step 3), TC-022978, TC-022978 (step 2), TC-022979, TC-022979 (step 2), TC-022980, TC-022980 (step 2), TC-022981, TC-022982, TC-022982 (step 2), TC-022983, TC-022984, TC-022985, TC-022986, TC-022986 (step 2), TC-022987, TC-022987 (step 2), TC-022988, TC-022990, TC-022990 (step 2), TC-022991, TC-022992, TC-022993, TC-022993 (step 2), TC-022994, TC-022994 (step 2), TC-022995, TC-022996, TC-023003, TC-023004, TC-023005, TC-023005 (step 2), TC-023006, TC-023006 (step 2), TC-023007, TC-023008</td></tr></tbody></table>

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

**98 test cases · 147 test data files** (87 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 98 · `needs_client_input` 98 · `requires_review` 94<br>**Example:** **TC-022774**<br>**Test case IDs:** TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856, TC-022934..TC-022943, TC-022945, TC-022947..TC-022958, TC-022984..TC-022988, TC-022990..TC-022996, TC-023009..TC-023010, TC-023012, TC-023014<br>

<details><summary>All 98 test cases (ID - name)</summary>

• **TC-022774** (BR85_TS1_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-022775 (BR85_TS1_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-022777 (BR85_TS1_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-022778 (BR85_TS1_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-022779 (BR85_TS1_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-022780 (BR85_TS1_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-022782 (BR85_TS1_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022783 (BR85_TS1_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-022789 (BR85_TS1_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-022790 (BR85_TS1_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-022791 (BR85_TS1_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-022792 (BR85_TS1_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-022793 (BR85_TS1_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-022796 (BR85_TS1_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-022797 (BR85_TS1_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-022798 (BR85_TS1_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022799 (BR85_TS1_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-022800 (BR85_TS1_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022801 (BR85_TS1_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022802 (BR85_TS1_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022803 (BR85_TS1_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-022804 (BR85_TS1_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-022805 (BR85_TS1_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-022806 (BR85_TS1_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022807 (BR85_TS1_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022808 (BR85_TS1_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022812 (BR85_TS1_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022814 (BR85_TS1_TC28) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022815 (BR85_TS1_TC29) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022816 (BR85_TS1_TC30) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022817 (BR85_TS1_TC31) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022818 (BR85_TS1_TC32) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-022819 (BR85_TS1_TC33) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-022820 (BR85_TS2_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022821 (BR85_TS2_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022823 (BR85_TS2_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022824 (BR85_TS2_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022825 (BR85_TS2_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022826 (BR85_TS2_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022828 (BR85_TS2_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022829 (BR85_TS2_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022834 (BR85_TS2_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022835 (BR85_TS2_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022836 (BR85_TS2_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022837 (BR85_TS2_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022840 (BR85_TS2_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022841 (BR85_TS2_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022842 (BR85_TS2_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022843 (BR85_TS2_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022844 (BR85_TS2_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022845 (BR85_TS2_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022846 (BR85_TS2_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022847 (BR85_TS2_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022848 (BR85_TS2_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022849 (BR85_TS2_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022850 (BR85_TS2_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022853 (BR85_TS2_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022854 (BR85_TS2_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022856 (BR85_TS2_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022934 (BR85_TS5_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-022935 (BR85_TS5_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-022936 (BR85_TS5_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-022937 (BR85_TS5_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-022938 (BR85_TS5_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022939 (BR85_TS5_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022940 (BR85_TS5_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-022941 (BR85_TS5_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-022942 (BR85_TS5_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022943 (BR85_TS5_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-022945 (BR85_TS5_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-022947 (BR85_TS6_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022948 (BR85_TS6_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022949 (BR85_TS6_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022950 (BR85_TS6_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022951 (BR85_TS6_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022952 (BR85_TS6_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022953 (BR85_TS6_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022954 (BR85_TS6_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022955 (BR85_TS6_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022956 (BR85_TS6_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022957 (BR85_TS6_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022958 (BR85_TS6_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022984 (BR85_TS9_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022985 (BR85_TS9_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-022986 (BR85_TS9_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-022987 (BR85_TS9_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-022988 (BR85_TS9_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022990 (BR85_TS9_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-022991 (BR85_TS10_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022992 (BR85_TS10_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022993 (BR85_TS10_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-022994 (BR85_TS10_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-022995 (BR85_TS10_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022996 (BR85_TS10_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023009 (BR85_TS6_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Product Code one byte over its documented maximum length (3) → declined (support to confirm)<br>• TC-023010 (BR85_TS9_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Account Number omitted → declined<br>• TC-023012 (BR85_TS57_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-023014 (BR85_TS9_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Terminal Identifier omitted → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-022774** (BR85_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",  // ❌ ACTUAL "884502730054848482868505116175739347215015310520491" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "227741",
      "ApprovalNumber": "KM6KXH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `884502730054848482868505116175739347215015310520491` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 147 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>006768415227909858762990736520873767968468715837750</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022935</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>014723441511164657265978319430809360586170781368304</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022807, TC-022807 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>017388242360890735478875554245083424252813600609761</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022848, TC-022848 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>055977557840383140722365644276421160859350942244473</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023009</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>071586710750689573644999732496199334101480085183600</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022948</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>092291162128347767403653296470412026218868177009418</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022844 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>095129041950603201949253413873618758704234521964061</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022953, TC-022953 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>099148152560673392491227948127821115753201041587749</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022954, TC-022954 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>102765696830640259590916092345241787202189746175657</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-022847, TC-022847 (step 2), TC-022847 (step 3), TC-022847 (step 4)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>105824132878911675796034719714933796508574775211361</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022806, TC-022806 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>113401595632240931361874366595682698747501508970604</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022937, TC-022937 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>144555317712624923322737486336026887697091698008200</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022841, TC-022841 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>144806496430591312598276757415358850438957517074875</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022821</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>171963243695349515346649171833857141715894859832698</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023014</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>214133528464938973958205906037126917051553571132368</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022799, TC-022799 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>214934604136953554468751559198183979893674814362799</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022800, TC-022800 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>218365669180818213822506275001519124321727778651595</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022957, TC-022957 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>232863685671472330814779472441259818961267005779399</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022846, TC-022846 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>235885821762613535331838296313437573571416484028589</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022815</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>267415861114240366155954896480623248275467704092230</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022798, TC-022798 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>295607590962424160294567636966164643145564833785033</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022985</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>295641969281674595378676960356470581223970699616083</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022817</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>299740104425152882304142760416003117548676958191836</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022940, TC-022940 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>301062365896911830653102236305894842174040150156052</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023012</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>306125207894656708062077124059138518785625287894834</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022941, TC-022941 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>308830776472733864672353449302609254018119092324137</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022934</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>333653884408392219576209087654653364804780504134869</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022803, TC-022803 (step 2), TC-022803 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>335172307248408887747129463412369764803971175302020</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022984</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>339315215919764249311945077589317442416677179963651</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022986, TC-022986 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>347103630020785048817856868165186588538771861861059</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022988</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>363854095389555104531101463398113842643827423194930</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022819</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>374734234542286805875640548654601635967051657817815</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022943</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>404237719724842908112388632639207327716563771523325</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022844</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426383767698610600956102606960944559802446297106250</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022995</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>431705659376848275954931126832697320017828517142283</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022842, TC-022842 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>432223461506487496874914069696884837258625960764937</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022947, TC-022958</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>432374990334110379727950863679897046104603515436443</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022802</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>434039867677335213260544185180522308286493573027238</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022938, TC-022938 (step 2), TC-022938 (step 3)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>450303975821349203674229054303044575615492238971316</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022945, TC-022945 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>486607402337964083886915568922256937919608502340221</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022804, TC-022804 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>523508002466261958939852326431483731730722114616516</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-022805, TC-022805 (step 2), TC-022805 (step 3), TC-022805 (step 4)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>525706697233092492538910939861393975198410402176236</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022942, TC-022942 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>566730687090551046991794316636956695300685088230110</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022950, TC-022950 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>606682776761866936690815627732657820938384144991961</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022949</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>630014023265593727231538985269487711938671983867711</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022987, TC-022987 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>647979236412576541469492605878981708844807052927173</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022837</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>648325730250509728516232443192855265022679359440496</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>13</td><td>TC-022820, TC-022823, TC-022824, TC-022825, TC-022826, TC-022828, TC-022829, TC-022834, TC-022835, TC-022836, TC-022853, TC-022854, TC-022856</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>677510094655603408944056018787822683007460748056817</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022801, TC-022801 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>729236164752156672363462861386985463750666720605360</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022939, TC-022939 (step 2), TC-022939 (step 3)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>757427207155822456761772638193069537927975458640496</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022845, TC-022845 (step 2), TC-022845 (step 3)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>759334197651139966266412107646179856754277024863240</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023010</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>766337193811755894464836682241853399282744892274169</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022936</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>767904228570048532255273416620855274872596397718600</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022990, TC-022990 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>783201026320094680141543702945068791207167132432664</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022849, TC-022849 (step 2)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>791700917796335769296050357357123772974689142915237</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022952, TC-022952 (step 2), TC-022952 (step 3)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>802166689952435297397846238963778680157004228185787</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022808</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807000896592540809065047292504007902382254968979632</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022775</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>816037431136866772155427584080087217905881556550938</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022991, TC-022996</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>819916082564301186784560278099696343718978529072615</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022840, TC-022840 (step 2)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>831225370653315551823245940029905957797846490841089</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022993, TC-022993 (step 2)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>845761053838119332587834565647313238965196304377790</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022802 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>873416239352492826207478149098241046679463422623799</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022818</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>884502730054848482868505116175739347215015310520491</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-022774, TC-022777, TC-022778, TC-022779, TC-022780, TC-022782, TC-022783, TC-022789, TC-022790, TC-022791, TC-022792, TC-022796, TC-022797, TC-022812, TC-022814</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>884989544597495830935324998145253998580272774827200</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022843, TC-022843 (step 2)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>901597243166199069091142480420671922502799378824417</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022850</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>925809847017661814177977691689790406277794326526530</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022992</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>928806348915909657571532834835439276561013814490325</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022951, TC-022951 (step 2), TC-022951 (step 3)</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>937194490857040922038332890865036731916308027959709</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022956</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>940473735471167646248203906566673279771880084217893</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022994, TC-022994 (step 2)</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>954026801178742902325609027984025509158422678391949</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022816</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>988311834764526961127301178064648031410847561709248</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022793</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>989920913833020495308762320997753783074976255149715</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022955, TC-022955 (step 2)</td></tr></tbody></table>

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

**109 test cases · 113 test data files** (105 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 109 · `needs_client_input` 109 · `requires_review` 109<br>**Example:** **TC-022774**<br>**Test case IDs:** TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022815, TC-022820..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856..TC-022858, TC-022860..TC-022863, TC-022865..TC-022866, TC-022872..TC-022875, TC-022878..TC-022889, TC-022892..TC-022893, TC-022895..TC-022897, TC-022899..TC-022902, TC-022904..TC-022905, TC-022910..TC-022913, TC-022916..TC-022927, TC-022930..TC-022931, TC-022933<br>

<details><summary>All 109 test cases (ID - name)</summary>

• **TC-022774** (BR85_TS1_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-022775 (BR85_TS1_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-022777 (BR85_TS1_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-022778 (BR85_TS1_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-022779 (BR85_TS1_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-022780 (BR85_TS1_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-022782 (BR85_TS1_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022783 (BR85_TS1_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-022789 (BR85_TS1_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-022790 (BR85_TS1_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-022791 (BR85_TS1_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-022792 (BR85_TS1_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-022793 (BR85_TS1_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-022796 (BR85_TS1_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-022797 (BR85_TS1_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-022798 (BR85_TS1_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022799 (BR85_TS1_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-022800 (BR85_TS1_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022801 (BR85_TS1_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022802 (BR85_TS1_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022803 (BR85_TS1_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-022804 (BR85_TS1_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-022805 (BR85_TS1_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-022806 (BR85_TS1_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022807 (BR85_TS1_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022808 (BR85_TS1_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022812 (BR85_TS1_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022814 (BR85_TS1_TC28) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022815 (BR85_TS1_TC29) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022820 (BR85_TS2_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022821 (BR85_TS2_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022823 (BR85_TS2_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022824 (BR85_TS2_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022825 (BR85_TS2_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022826 (BR85_TS2_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022828 (BR85_TS2_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022829 (BR85_TS2_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022834 (BR85_TS2_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022835 (BR85_TS2_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022836 (BR85_TS2_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022837 (BR85_TS2_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022840 (BR85_TS2_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022841 (BR85_TS2_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022842 (BR85_TS2_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022843 (BR85_TS2_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022844 (BR85_TS2_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022845 (BR85_TS2_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022846 (BR85_TS2_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022847 (BR85_TS2_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022848 (BR85_TS2_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022849 (BR85_TS2_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022850 (BR85_TS2_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022853 (BR85_TS2_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022854 (BR85_TS2_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022856 (BR85_TS2_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022857 (BR85_TS3_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022858 (BR85_TS3_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022860 (BR85_TS3_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022861 (BR85_TS3_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022862 (BR85_TS3_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022863 (BR85_TS3_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022865 (BR85_TS3_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022866 (BR85_TS3_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022872 (BR85_TS3_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022873 (BR85_TS3_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022874 (BR85_TS3_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022875 (BR85_TS3_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022878 (BR85_TS3_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-022879 (BR85_TS3_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022880 (BR85_TS3_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022881 (BR85_TS3_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022882 (BR85_TS3_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022883 (BR85_TS3_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022884 (BR85_TS3_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022885 (BR85_TS3_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022886 (BR85_TS3_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022887 (BR85_TS3_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022888 (BR85_TS3_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022889 (BR85_TS3_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022892 (BR85_TS3_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022893 (BR85_TS3_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022895 (BR85_TS3_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022896 (BR85_TS4_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022897 (BR85_TS4_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022899 (BR85_TS4_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022900 (BR85_TS4_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022901 (BR85_TS4_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022902 (BR85_TS4_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022904 (BR85_TS4_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022905 (BR85_TS4_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022910 (BR85_TS4_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022911 (BR85_TS4_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022912 (BR85_TS4_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022913 (BR85_TS4_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022916 (BR85_TS4_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-022917 (BR85_TS4_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022918 (BR85_TS4_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022919 (BR85_TS4_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022920 (BR85_TS4_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022921 (BR85_TS4_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022922 (BR85_TS4_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022923 (BR85_TS4_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022924 (BR85_TS4_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022925 (BR85_TS4_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022926 (BR85_TS4_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022927 (BR85_TS4_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022930 (BR85_TS4_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022931 (BR85_TS4_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022933 (BR85_TS4_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-022774** (BR85_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "227741",
      "ApprovalNumber": "KM6KXH",  // ❌ ACTUAL "KM6KXH" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `KM6KXH` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 113 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>02ZL4I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022883</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0L766Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022841</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0YOUOI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022917</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1U4AQK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022803</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>20BDJ3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022806</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>27IJNZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022850</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4RQ1OT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022923</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4XUPTG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022801</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>53XOAH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022808</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5ISXB2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022884</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5TQN0X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022845 (step 3)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>634X53</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022884 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>63EEV0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022885</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>65LH5H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022848</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7DW1K0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022798</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9XOJRZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022888</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A97VF3</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-022857, TC-022858, TC-022860, TC-022861, TC-022862, TC-022863, TC-022865, TC-022866, TC-022872, TC-022873, TC-022874, TC-022875, TC-022878, TC-022892, TC-022893, TC-022895</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DEDU3W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022927</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E0H13U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022805</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EG1EUX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022804</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F1HTEJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022922 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F45C2K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022800</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FY8XIO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022807</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G9NT5S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022840</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IVQ2CX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022803 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JCUU41</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022921</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JEM1NX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022889</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JF26GY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022920</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JM697L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022843</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JRYMQB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022799</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K60S50</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022919</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K8XKCJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022881</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KM6KXH</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-022774, TC-022775, TC-022777, TC-022778, TC-022779, TC-022780, TC-022782, TC-022783, TC-022789, TC-022790, TC-022791, TC-022792, TC-022793, TC-022796, TC-022797, TC-022812, TC-022814, TC-022815</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KMCN0V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022879</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KR8VAD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022924</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KRPC1X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022845</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KYLMFS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022846</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LEX8A9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022887</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LSFMUF</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-022820, TC-022821, TC-022823, TC-022824, TC-022825, TC-022826, TC-022828, TC-022829, TC-022834, TC-022835, TC-022836, TC-022837, TC-022853, TC-022854, TC-022856</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MKVQ1A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022802</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NTZYI5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022880</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OZR9IM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022849</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RF10PA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022922</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RTETH2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022886</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S3UYNW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022847</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WTEE1F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022918</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X91HZV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022926</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XR4HJX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022925</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YC8Y0W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022842</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YFB87N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022882</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Z92CKR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-022844</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZD5TCB</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-022896, TC-022897, TC-022899, TC-022900, TC-022901, TC-022902, TC-022904, TC-022905, TC-022910, TC-022911, TC-022912, TC-022913, TC-022916, TC-022930, TC-022931, TC-022933</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 24 · `requires_review` 24<br>**Example:** **TC-022806**<br>**Test case IDs:** TC-022806..TC-022808, TC-022848..TC-022850, TC-022887..TC-022889, TC-022925..TC-022927, TC-022942..TC-022943, TC-022955..TC-022956, TC-022967..TC-022968, TC-022980..TC-022981, TC-022988, TC-022995, TC-023001, TC-023007<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-022806** (BR85_TS1_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022807 (BR85_TS1_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022808 (BR85_TS1_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022848 (BR85_TS2_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022849 (BR85_TS2_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022850 (BR85_TS2_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022887 (BR85_TS3_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022888 (BR85_TS3_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022889 (BR85_TS3_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022925 (BR85_TS4_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022926 (BR85_TS4_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022927 (BR85_TS4_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022942 (BR85_TS5_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022943 (BR85_TS5_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-022955 (BR85_TS6_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022956 (BR85_TS6_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022967 (BR85_TS7_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022968 (BR85_TS7_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022980 (BR85_TS8_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022981 (BR85_TS8_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022988 (BR85_TS9_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022995 (BR85_TS10_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023001 (BR85_TS11_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023007 (BR85_TS12_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-022806** (BR85_TS1_TC24) · Positive · running_total<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022806.step1.purchase.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022806.step1.purchase.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "173548469506130421775701",
      "CardDiscretionaryBlockData": "105824132878911675796034719714933796508574775211361",
      "EncryptedPINBlockData": "9F8630D199DA195B52EE662E9D05BC32D8ED",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "228061",
      "ApprovalNumber": "20BDJ3",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9666774953",
      "JobNumber": "5613882025",
      "DriverIdentificationNumber": "2196298532",
      "FleetEmployeeNumber": "5008943269",
      "License": "2891206949",
      "JobID": "588196139568",
      "Department": "116447043140",
      "CustomerData": "617953499333",
      "UserID": "757369057164",
      "VehicleID": "00499761",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-022806.step2.reversal.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022806.step2.reversal.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "173548469506130421775701",
      "CardDiscretionaryBlockData": "105824132878911675796034719714933796508574775211361",
      "EncryptedPINBlockData": "D763A9732B7A11E0CEF8413D3CC35505A1C3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "228061",
      "ApprovalNumber": "OTXWTH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8500503570",
      "JobNumber": "5365239631",
      "DriverIdentificationNumber": "4934922038",
      "FleetEmployeeNumber": "8791263771",
      "License": "1467880522",
      "JobID": "993373810750",
      "Department": "635168506114",
      "CustomerData": "959980458185",
      "UserID": "681489592959",
      "VehicleID": "86031182",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-022806.step3.totals.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022806.step3.totals.json>))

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
      "HardwareVersion": "0ZSU8JOZ",
      "SoftwareVersion": "8684KSAN",
      "FirmwareVersion": "BCG4G6SE",
      "SequenceNumber": "228062",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-022806.step3.totals.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022806.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-022806 (step 3), TC-022807 (step 3), TC-022808 (step 2), TC-022848 (step 3), TC-022849 (step 3), TC-022850 (step 2), TC-022887 (step 3), TC-022888 (step 3), TC-022889 (step 2), TC-022925 (step 3), TC-022926 (step 3), TC-022927 (step 2), TC-022942 (step 3), TC-022943 (step 2), TC-022955 (step 3), TC-022956 (step 2), TC-022967 (step 3), TC-022968 (step 2), TC-022980 (step 3), TC-022981 (step 2), TC-022988 (step 2), TC-022995 (step 2), TC-023001 (step 2), TC-023007 (step 2)</td></tr></tbody></table>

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 12 · `requires_review` 12<br>**Example:** **TC-022800**<br>**Test case IDs:** TC-022800..TC-022802, TC-022842..TC-022844, TC-022881..TC-022883, TC-022919..TC-022921<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-022800** (BR85_TS1_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022801 (BR85_TS1_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022802 (BR85_TS1_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022842 (BR85_TS2_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022843 (BR85_TS2_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022844 (BR85_TS2_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022881 (BR85_TS3_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022882 (BR85_TS3_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022883 (BR85_TS3_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022919 (BR85_TS4_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022920 (BR85_TS4_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022921 (BR85_TS4_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-022800** (BR85_TS1_TC18) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022800.step1.purchase.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022800.step1.purchase.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "604118209191862744000810",
      "CardDiscretionaryBlockData": "214934604136953554468751559198183979893674814362799",
      "EncryptedPINBlockData": "87ABEB5C962A0B5A44C27A921246DF859729",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "228001",
      "ApprovalNumber": "F45C2K",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2718504451",
      "JobNumber": "4326500081",
      "DriverIdentificationNumber": "8481450403",
      "FleetEmployeeNumber": "7511240885",
      "License": "3695544881",
      "JobID": "474002694121",
      "Department": "026050364938",
      "CustomerData": "269835528024",
      "UserID": "692160153395",
      "VehicleID": "78396092",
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-022800.step2.void.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022800.step2.void.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "604118209191862744000810",
      "CardDiscretionaryBlockData": "214934604136953554468751559198183979893674814362799",
      "EncryptedPINBlockData": "7A54A5956705C0F6023DC4CC2FABA02E054D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "228001",
      "ApprovalNumber": "UNZU6G",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4542872478",
      "JobNumber": "5768694732",
      "DriverIdentificationNumber": "2379478618",
      "FleetEmployeeNumber": "9999548392",
      "License": "7391546264",
      "JobID": "746781178734",
      "Department": "355655774397",
      "CustomerData": "733821018628",
      "UserID": "062857868840",
      "VehicleID": "79332118",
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-022800.step2.void.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022800.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>12</td><td>TC-022800 (step 2), TC-022801 (step 2), TC-022802 (step 2), TC-022842 (step 2), TC-022843 (step 2), TC-022844 (step 2), TC-022881 (step 2), TC-022882 (step 2), TC-022883 (step 2), TC-022919 (step 2), TC-022920 (step 2), TC-022921 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022814**<br>**Test case IDs:** TC-022814, TC-022856, TC-022895, TC-022933<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022814** (BR85_TS1_TC28) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022856 (BR85_TS2_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022895 (BR85_TS3_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022933 (BR85_TS4_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-022814** (BR85_TS1_TC28) · Positive · response_check<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022814.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022814.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "228141",
      "ApprovalNumber": "KM6KXH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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
          "VariableInformation": "5673"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-022814.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022814.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-022814, TC-022856, TC-022895, TC-022933</td></tr></tbody></table>

</details>

---

## Defect 7: NFC Payment Tokenization Data Segment is sent without its Segment Type 123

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-022916**<br>**Test case IDs:** TC-022916<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-022916** (BR85_TS4_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-022916** (BR85_TS4_TC13) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022916.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022916.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "959406510962095134683099",
      "CardDiscretionaryBlockData": "870286828690438700843790428740838677765894760273261",
      "EncryptedPINBlockData": "B695DDBFCF86CADE3818360264E7A48E35D5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "229161",
      "ApprovalNumber": "ZD5TCB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5073874035",
      "JobNumber": "4669265875",
      "DriverIdentificationNumber": "6105120470",
      "FleetEmployeeNumber": "9645124308",
      "License": "2892010676",
      "JobID": "734982518152",
      "Department": "246739900849",
      "CustomerData": "885776143875",
      "UserID": "494829791554",
      "VehicleID": "80499392",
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
      "TokenPANSuffix": "5678",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-022916.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022916.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-022916</td></tr></tbody></table>

</details>

---

## Defect 8: Follow-up references an original transaction of the wrong type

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-022986**<br>**Test case IDs:** TC-022986..TC-022987, TC-022993..TC-022994, TC-022999..TC-023000, TC-023005..TC-023006<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-022986** (BR85_TS9_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-022987 (BR85_TS9_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-022993 (BR85_TS10_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-022994 (BR85_TS10_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-022999 (BR85_TS11_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023000 (BR85_TS11_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-023005 (BR85_TS12_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023006 (BR85_TS12_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-022986** (BR85_TS9_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "REVERSAL",
  "category_label": "Purchase Reversal",
  "role": "reversal",
  "message": "Purchase Reversal",
  "code": "8",  // ❌ ACTUAL "reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)" → ✅ EXPECTED: reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion  [D-LIF-013]
  "prompt_code": null,
  "entry_code": "90",
  "of": 1,
  "links": "gen:FLOW-EMV-RETURN-VOID:2",
  "amount": null,
  "follow_on": true,
  "independent": false,
  "required_segments": [
    "100",
    "102"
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
  "prior_outcome_basis": {
    "why": "the spec states no outcome this step needs from the one it follows"
  },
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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-022986.step1.return.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022986.step1.return.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "553091326338803241136361",
      "CardDiscretionaryBlockData": "339315215919764249311945077589317442416677179963651",
      "EncryptedPINBlockData": "4455DF1E29B829A53807A55FBB4FDA049D2C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "229861",
      "ApprovalNumber": "Y8B5JY",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0625683753",
      "JobNumber": "1170123928",
      "DriverIdentificationNumber": "3349087850",
      "FleetEmployeeNumber": "0730116533",
      "License": "6182975472",
      "JobID": "103980732303",
      "Department": "557708806579",
      "CustomerData": "751355045008",
      "UserID": "855338743046",
      "VehicleID": "25036391",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-022986.step2.reversal.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022986.step2.reversal.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "553091326338803241136361",
      "CardDiscretionaryBlockData": "339315215919764249311945077589317442416677179963651",
      "EncryptedPINBlockData": "BE8FAE86AC81402FDAB1C0AAF8AD6AF37016",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "229861",
      "ApprovalNumber": "TJ2SXJ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5144884736",
      "JobNumber": "9110671080",
      "DriverIdentificationNumber": "6793066545",
      "FleetEmployeeNumber": "8124248773",
      "License": "8480015114",
      "JobID": "317340529544",
      "Department": "844456845958",
      "CustomerData": "173584022676",
      "UserID": "217736452127",
      "VehicleID": "53917660",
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>8</td><td>TC-022986 (step 2), TC-022987 (step 2), TC-022993 (step 2), TC-022994 (step 2), TC-022999 (step 2), TC-023000 (step 2), TC-023005 (step 2), TC-023006 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 9: Fuel product amounts do not add up to the Fuel Purchase Amount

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

**184 test cases · 269 test data files** (169 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 184 · `needs_client_input` 184 · `requires_review` 184<br>**Example:** **TC-022774**<br>**Test case IDs:** TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856..TC-022858, TC-022860..TC-022863, TC-022865..TC-022866, TC-022872..TC-022875, TC-022878..TC-022889, TC-022892..TC-022893, TC-022895..TC-022897, TC-022899..TC-022902, TC-022904..TC-022905, TC-022910..TC-022913, TC-022916..TC-022927, TC-022930..TC-022931, TC-022933..TC-022943, TC-022945, TC-022947..TC-022968, TC-022970..TC-022988, TC-022990..TC-023008<br>

<details><summary>All 184 test cases (ID - name)</summary>

• **TC-022774** (BR85_TS1_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-022775 (BR85_TS1_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083]<br>• TC-022777 (BR85_TS1_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-022778 (BR85_TS1_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-022779 (BR85_TS1_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-022780 (BR85_TS1_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-022782 (BR85_TS1_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022783 (BR85_TS1_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-022789 (BR85_TS1_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-022790 (BR85_TS1_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-022791 (BR85_TS1_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-022792 (BR85_TS1_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-022793 (BR85_TS1_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-022796 (BR85_TS1_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-022797 (BR85_TS1_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-022798 (BR85_TS1_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022799 (BR85_TS1_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-022800 (BR85_TS1_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022801 (BR85_TS1_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-022802 (BR85_TS1_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-022803 (BR85_TS1_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-022804 (BR85_TS1_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-022805 (BR85_TS1_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-022806 (BR85_TS1_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022807 (BR85_TS1_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022808 (BR85_TS1_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022812 (BR85_TS1_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022814 (BR85_TS1_TC28) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-022815 (BR85_TS1_TC29) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022816 (BR85_TS1_TC30) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022817 (BR85_TS1_TC31) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022818 (BR85_TS1_TC32) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-022819 (BR85_TS1_TC33) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-022820 (BR85_TS2_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022821 (BR85_TS2_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022823 (BR85_TS2_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022824 (BR85_TS2_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022825 (BR85_TS2_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022826 (BR85_TS2_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022828 (BR85_TS2_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022829 (BR85_TS2_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022834 (BR85_TS2_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022835 (BR85_TS2_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022836 (BR85_TS2_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022837 (BR85_TS2_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022840 (BR85_TS2_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022841 (BR85_TS2_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022842 (BR85_TS2_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022843 (BR85_TS2_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022844 (BR85_TS2_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022845 (BR85_TS2_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022846 (BR85_TS2_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022847 (BR85_TS2_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022848 (BR85_TS2_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022849 (BR85_TS2_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022850 (BR85_TS2_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022853 (BR85_TS2_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022854 (BR85_TS2_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022856 (BR85_TS2_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022857 (BR85_TS3_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022858 (BR85_TS3_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022860 (BR85_TS3_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022861 (BR85_TS3_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022862 (BR85_TS3_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022863 (BR85_TS3_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022865 (BR85_TS3_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022866 (BR85_TS3_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022872 (BR85_TS3_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022873 (BR85_TS3_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022874 (BR85_TS3_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022875 (BR85_TS3_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022878 (BR85_TS3_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-022879 (BR85_TS3_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022880 (BR85_TS3_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022881 (BR85_TS3_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022882 (BR85_TS3_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022883 (BR85_TS3_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022884 (BR85_TS3_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022885 (BR85_TS3_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022886 (BR85_TS3_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022887 (BR85_TS3_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022888 (BR85_TS3_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022889 (BR85_TS3_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022892 (BR85_TS3_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022893 (BR85_TS3_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022895 (BR85_TS3_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022896 (BR85_TS4_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-022897 (BR85_TS4_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022899 (BR85_TS4_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-022900 (BR85_TS4_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022901 (BR85_TS4_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-022902 (BR85_TS4_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-022904 (BR85_TS4_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022905 (BR85_TS4_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-022910 (BR85_TS4_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-022911 (BR85_TS4_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-022912 (BR85_TS4_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-022913 (BR85_TS4_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022916 (BR85_TS4_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-022917 (BR85_TS4_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022918 (BR85_TS4_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-022919 (BR85_TS4_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022920 (BR85_TS4_TC17) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-022921 (BR85_TS4_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-022922 (BR85_TS4_TC19) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-022923 (BR85_TS4_TC20) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-022924 (BR85_TS4_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-022925 (BR85_TS4_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022926 (BR85_TS4_TC23) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022927 (BR85_TS4_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022930 (BR85_TS4_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022931 (BR85_TS4_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022933 (BR85_TS4_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-022934 (BR85_TS5_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-022935 (BR85_TS5_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-022936 (BR85_TS5_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-022937 (BR85_TS5_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-022938 (BR85_TS5_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022939 (BR85_TS5_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022940 (BR85_TS5_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-022941 (BR85_TS5_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-022942 (BR85_TS5_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022943 (BR85_TS5_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-022945 (BR85_TS5_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-022947 (BR85_TS6_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022948 (BR85_TS6_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022949 (BR85_TS6_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022950 (BR85_TS6_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022951 (BR85_TS6_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022952 (BR85_TS6_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022953 (BR85_TS6_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022954 (BR85_TS6_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022955 (BR85_TS6_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022956 (BR85_TS6_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022957 (BR85_TS6_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022958 (BR85_TS6_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022959 (BR85_TS7_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022960 (BR85_TS7_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022961 (BR85_TS7_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022962 (BR85_TS7_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022963 (BR85_TS7_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022964 (BR85_TS7_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022965 (BR85_TS7_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022966 (BR85_TS7_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022967 (BR85_TS7_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022968 (BR85_TS7_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022970 (BR85_TS7_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022971 (BR85_TS7_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022972 (BR85_TS8_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022973 (BR85_TS8_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022974 (BR85_TS8_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022975 (BR85_TS8_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022976 (BR85_TS8_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022977 (BR85_TS8_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022978 (BR85_TS8_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022979 (BR85_TS8_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022980 (BR85_TS8_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022981 (BR85_TS8_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022982 (BR85_TS8_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022983 (BR85_TS8_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022984 (BR85_TS9_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022985 (BR85_TS9_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-022986 (BR85_TS9_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-022987 (BR85_TS9_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-022988 (BR85_TS9_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022990 (BR85_TS9_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-022991 (BR85_TS10_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022992 (BR85_TS10_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022993 (BR85_TS10_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-022994 (BR85_TS10_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-022995 (BR85_TS10_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022996 (BR85_TS10_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022997 (BR85_TS11_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022998 (BR85_TS11_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022999 (BR85_TS11_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023000 (BR85_TS11_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-023001 (BR85_TS11_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023002 (BR85_TS11_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023003 (BR85_TS12_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023004 (BR85_TS12_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-023005 (BR85_TS12_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023006 (BR85_TS12_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-023007 (BR85_TS12_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023008 (BR85_TS12_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-022774** (BR85_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "227741",
      "ApprovalNumber": "KM6KXH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-022774.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022774.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 269 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>261</td><td>TC-022774, TC-022775, TC-022777, TC-022778, TC-022779, TC-022780, TC-022782, TC-022783, TC-022789, TC-022790, TC-022791, TC-022792, TC-022793, TC-022796, TC-022797, TC-022798, TC-022798 (step 2), TC-022799, TC-022799 (step 2), TC-022800, TC-022801, TC-022802, TC-022803, TC-022803 (step 2), TC-022803 (step 3), TC-022804, TC-022804 (step 2), TC-022805, TC-022805 (step 2), TC-022805 (step 3), TC-022805 (step 4), TC-022806, TC-022806 (step 2), TC-022807, TC-022807 (step 2), TC-022808, TC-022812, TC-022814, TC-022815, TC-022816, TC-022817, TC-022818, TC-022819, TC-022820, TC-022821, TC-022823, TC-022824, TC-022825, TC-022826, TC-022828, TC-022829, TC-022834, TC-022835, TC-022836, TC-022837, TC-022840, TC-022840 (step 2), TC-022841, TC-022841 (step 2), TC-022842, TC-022843, TC-022844, TC-022845, TC-022845 (step 2), TC-022845 (step 3), TC-022846, TC-022846 (step 2), TC-022847, TC-022847 (step 2), TC-022847 (step 3), TC-022847 (step 4), TC-022848, TC-022848 (step 2), TC-022849, TC-022849 (step 2), TC-022850, TC-022853, TC-022854, TC-022856, TC-022857, TC-022858, TC-022860, TC-022861, TC-022862, TC-022863, TC-022865, TC-022866, TC-022872, TC-022873, TC-022874, TC-022875, TC-022878, TC-022879, TC-022879 (step 2), TC-022880, TC-022880 (step 2), TC-022881, TC-022882, TC-022883, TC-022884, TC-022884 (step 2), TC-022884 (step 3), TC-022885, TC-022885 (step 2), TC-022886, TC-022886 (step 2), TC-022886 (step 3), TC-022886 (step 4), TC-022887, TC-022887 (step 2), TC-022888, TC-022888 (step 2), TC-022889, TC-022892, TC-022893, TC-022895, TC-022896, TC-022897, TC-022899, TC-022900, TC-022901, TC-022902, TC-022904, TC-022905, TC-022910, TC-022911, TC-022912, TC-022913, TC-022916, TC-022917, TC-022917 (step 2), TC-022918, TC-022918 (step 2), TC-022919, TC-022920, TC-022921, TC-022922, TC-022922 (step 2), TC-022922 (step 3), TC-022923, TC-022923 (step 2), TC-022924, TC-022924 (step 2), TC-022924 (step 3), TC-022924 (step 4), TC-022925, TC-022925 (step 2), TC-022926, TC-022926 (step 2), TC-022927, TC-022930, TC-022931, TC-022933, TC-022934, TC-022935, TC-022936, TC-022937, TC-022937 (step 2), TC-022938, TC-022938 (step 2), TC-022938 (step 3), TC-022939, TC-022939 (step 2), TC-022939 (step 3), TC-022940, TC-022941, TC-022942, TC-022942 (step 2), TC-022943, TC-022945, TC-022945 (step 2), TC-022947, TC-022948, TC-022949, TC-022950, TC-022950 (step 2), TC-022951, TC-022951 (step 2), TC-022951 (step 3), TC-022952, TC-022952 (step 2), TC-022952 (step 3), TC-022953, TC-022954, TC-022955, TC-022955 (step 2), TC-022956, TC-022957, TC-022957 (step 2), TC-022958, TC-022959, TC-022960, TC-022961, TC-022962, TC-022962 (step 2), TC-022963, TC-022963 (step 2), TC-022963 (step 3), TC-022964, TC-022964 (step 2), TC-022964 (step 3), TC-022965, TC-022966, TC-022967, TC-022967 (step 2), TC-022968, TC-022970, TC-022970 (step 2), TC-022971, TC-022972, TC-022973, TC-022974, TC-022975, TC-022975 (step 2), TC-022976, TC-022976 (step 2), TC-022976 (step 3), TC-022977, TC-022977 (step 2), TC-022977 (step 3), TC-022978, TC-022979, TC-022980, TC-022980 (step 2), TC-022981, TC-022982, TC-022982 (step 2), TC-022983, TC-022984, TC-022985, TC-022986, TC-022986 (step 2), TC-022987, TC-022987 (step 2), TC-022988, TC-022990, TC-022990 (step 2), TC-022991, TC-022992, TC-022993, TC-022993 (step 2), TC-022994, TC-022994 (step 2), TC-022995, TC-022996, TC-022997, TC-022998, TC-022999, TC-022999 (step 2), TC-023000, TC-023000 (step 2), TC-023001, TC-023002, TC-023003, TC-023004, TC-023005, TC-023005 (step 2), TC-023006, TC-023006 (step 2), TC-023007, TC-023008</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-022940 (step 2), TC-022953 (step 2), TC-022965 (step 2), TC-022978 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-022941 (step 2), TC-022954 (step 2), TC-022966 (step 2), TC-022979 (step 2)</td></tr></tbody></table>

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

**88 test cases · 101 test data files** (77 positive / 11 negative)<br>**DEV status of these test cases:** `pending_sme` 88 · `needs_client_input` 88 · `requires_review` 88<br>**Example:** **TC-022934**<br>**Test case IDs:** TC-022798, TC-022800, TC-022806, TC-022815..TC-022819, TC-022840, TC-022842, TC-022848, TC-022879, TC-022881, TC-022887, TC-022917, TC-022919, TC-022925, TC-022934..TC-022943, TC-022945, TC-022947..TC-022968, TC-022970..TC-022988, TC-022990..TC-023008<br>

<details><summary>All 88 test cases (ID - name)</summary>

• TC-022798 (BR85_TS1_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-022800 (BR85_TS1_TC18) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-022806 (BR85_TS1_TC24) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-022815 (BR85_TS1_TC29) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-022816 (BR85_TS1_TC30) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-022817 (BR85_TS1_TC31) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-022818 (BR85_TS1_TC32) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-022819 (BR85_TS1_TC33) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-022840 (BR85_TS2_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022842 (BR85_TS2_TC15) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022848 (BR85_TS2_TC21) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022879 (BR85_TS3_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022881 (BR85_TS3_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022887 (BR85_TS3_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022917 (BR85_TS4_TC14) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-022919 (BR85_TS4_TC16) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-022925 (BR85_TS4_TC22) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-022934** (BR85_TS5_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-022935 (BR85_TS5_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083]<br>• TC-022936 (BR85_TS5_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-022937 (BR85_TS5_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-022938 (BR85_TS5_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022939 (BR85_TS5_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-022940 (BR85_TS5_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-022941 (BR85_TS5_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-022942 (BR85_TS5_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-022943 (BR85_TS5_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-022945 (BR85_TS5_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-022947 (BR85_TS6_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022948 (BR85_TS6_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022949 (BR85_TS6_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022950 (BR85_TS6_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022951 (BR85_TS6_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022952 (BR85_TS6_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022953 (BR85_TS6_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022954 (BR85_TS6_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022955 (BR85_TS6_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022956 (BR85_TS6_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022957 (BR85_TS6_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022958 (BR85_TS6_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022959 (BR85_TS7_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022960 (BR85_TS7_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022961 (BR85_TS7_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022962 (BR85_TS7_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022963 (BR85_TS7_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022964 (BR85_TS7_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022965 (BR85_TS7_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022966 (BR85_TS7_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022967 (BR85_TS7_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022968 (BR85_TS7_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022970 (BR85_TS7_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022971 (BR85_TS7_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022972 (BR85_TS8_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-022973 (BR85_TS8_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022974 (BR85_TS8_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-022975 (BR85_TS8_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022976 (BR85_TS8_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022977 (BR85_TS8_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022978 (BR85_TS8_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022979 (BR85_TS8_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022980 (BR85_TS8_TC9) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022981 (BR85_TS8_TC10) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022982 (BR85_TS8_TC11) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022983 (BR85_TS8_TC12) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022984 (BR85_TS9_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022985 (BR85_TS9_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083]<br>• TC-022986 (BR85_TS9_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-022987 (BR85_TS9_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-022988 (BR85_TS9_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022990 (BR85_TS9_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-022991 (BR85_TS10_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022992 (BR85_TS10_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022993 (BR85_TS10_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-022994 (BR85_TS10_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-022995 (BR85_TS10_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022996 (BR85_TS10_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022997 (BR85_TS11_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022998 (BR85_TS11_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-022999 (BR85_TS11_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023000 (BR85_TS11_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-023001 (BR85_TS11_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023002 (BR85_TS11_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023003 (BR85_TS12_TC1) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023004 (BR85_TS12_TC2) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm)<br>• TC-023005 (BR85_TS12_TC3) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-023006 (BR85_TS12_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-023007 (BR85_TS12_TC5) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023008 (BR85_TS12_TC6) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-022934** (BR85_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-022934.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022934.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "581927968936510166510485",
      "CardDiscretionaryBlockData": "308830776472733864672353449302609254018119092324137",
      "EncryptedPINBlockData": "DD025FCD858C6569B5E1CD6E6F7AB496414D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "229341",
      "ApprovalNumber": "XYZOGM",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5871292510",
      "JobNumber": "2540294050",
      "DriverIdentificationNumber": "8085323528",
      "FleetEmployeeNumber": "6805169847",
      "License": "9827155722",
      "JobID": "466795271029",
      "Department": "684927055197",
      "CustomerData": "835805692881",
      "UserID": "161405074754",
      "VehicleID": "39101001",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-022934.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022934.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 101 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>101</td><td>TC-022798 (step 2), TC-022800 (step 2), TC-022806 (step 2), TC-022815, TC-022816, TC-022817, TC-022818, TC-022819, TC-022840 (step 2), TC-022842 (step 2), TC-022848 (step 2), TC-022879 (step 2), TC-022881 (step 2), TC-022887 (step 2), TC-022917 (step 2), TC-022919 (step 2), TC-022925 (step 2), TC-022934, TC-022935, TC-022936, TC-022937, TC-022938, TC-022938 (step 3), TC-022939, TC-022940, TC-022941, TC-022942, TC-022943, TC-022945, TC-022947, TC-022948, TC-022949, TC-022950, TC-022951, TC-022951 (step 3), TC-022952, TC-022953, TC-022954, TC-022955, TC-022956, TC-022957, TC-022958, TC-022959, TC-022960, TC-022961, TC-022962, TC-022963, TC-022963 (step 3), TC-022964, TC-022965, TC-022966, TC-022967, TC-022968, TC-022970, TC-022971, TC-022972, TC-022973, TC-022974, TC-022975, TC-022976, TC-022976 (step 3), TC-022977, TC-022978, TC-022979, TC-022980, TC-022981, TC-022982, TC-022983, TC-022984, TC-022985, TC-022986, TC-022986 (step 2), TC-022987, TC-022987 (step 2), TC-022988, TC-022990, TC-022990 (step 2), TC-022991, TC-022992, TC-022993, TC-022993 (step 2), TC-022994, TC-022994 (step 2), TC-022995, TC-022996, TC-022997, TC-022998, TC-022999, TC-022999 (step 2), TC-023000, TC-023000 (step 2), TC-023001, TC-023002, TC-023003, TC-023004, TC-023005, TC-023005 (step 2), TC-023006, TC-023006 (step 2), TC-023007, TC-023008</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022782**<br>**Test case IDs:** TC-022782, TC-022828, TC-022865, TC-022904<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022782** (BR85_TS1_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-022828 (BR85_TS2_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022865 (BR85_TS3_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-022904 (BR85_TS4_TC7) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-022782** (BR85_TS1_TC7) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022782.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022782.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "227821",
      "ApprovalNumber": "KM6KXH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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
          "VariableInformation": "25781974"  // ❌ ACTUAL "25781974" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `25781974` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '25781974' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-022782.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022782.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>25781974</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022782</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>49166166</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022904</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>59037589</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022865</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>60437020</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-022828</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022812**<br>**Test case IDs:** TC-022812, TC-022854, TC-022893, TC-022931<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022812** (BR85_TS1_TC27) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-022854 (BR85_TS2_TC25) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022893 (BR85_TS3_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-022931 (BR85_TS4_TC26) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-022812** (BR85_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022812.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022812.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "228121",
      "ApprovalNumber": "KM6KXH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-022812.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022812.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-022812, TC-022854, TC-022893, TC-022931</td></tr></tbody></table>

</details>

---

## Defect 13: Partial Approval Indicator in Table 009 contradicts Element 121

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-022778**<br>**Test case IDs:** TC-022778, TC-022824, TC-022861, TC-022900<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-022778** (BR85_TS1_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-022824 (BR85_TS2_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022861 (BR85_TS3_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-022900 (BR85_TS4_TC4) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-022778** (BR85_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022778.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022778.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "986233968243156967004618",
      "CardDiscretionaryBlockData": "884502730054848482868505116175739347215015310520491",
      "EncryptedPINBlockData": "6F84AF22F806D3156E6EA4D01A5FED7AD85D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "227781",
      "ApprovalNumber": "KM6KXH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1552128785",
      "JobNumber": "4975749020",
      "DriverIdentificationNumber": "1842516016",
      "FleetEmployeeNumber": "8263079395",
      "License": "7284973724",
      "JobID": "684803989992",
      "Department": "759116439303",
      "CustomerData": "553049579480",
      "UserID": "142025538920",
      "VehicleID": "00080748",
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
      "SegmentLength": "033",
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
          "VariableInformationIndicator": "009",
          "VariableInformationLength": "001",
          "VariableInformation": "0"  // ❌ ACTUAL "0" → ✅ EXPECTED: 1  [D-VI-057]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-022778.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022778.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>4</td><td>TC-022778, TC-022824, TC-022861, TC-022900</td></tr></tbody></table>

</details>

---

## Defect 14: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-022916**<br>**Test case IDs:** TC-022916<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-022916** (BR85_TS4_TC13) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-022916** (BR85_TS4_TC13) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022916.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022916.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "053"
      },
      "AccountNumber": "959406510962095134683099",
      "CardDiscretionaryBlockData": "870286828690438700843790428740838677765894760273261",
      "EncryptedPINBlockData": "B695DDBFCF86CADE3818360264E7A48E35D5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "229161",
      "ApprovalNumber": "ZD5TCB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5073874035",
      "JobNumber": "4669265875",
      "DriverIdentificationNumber": "6105120470",
      "FleetEmployeeNumber": "9645124308",
      "License": "2892010676",
      "JobID": "734982518152",
      "Department": "246739900849",
      "CustomerData": "885776143875",
      "UserID": "494829791554",
      "VehicleID": "80499392",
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
      "TokenPANSuffix": "5678",  // ❌ ACTUAL "5678" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `5678` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-022916.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022916.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>5678</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-022916</td></tr></tbody></table>

</details>

---

## Defect 15: Step message label does not match the transaction actually sent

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

15

</td>
<td align="left" valign="top">

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-022990**<br>**Test case IDs:** TC-022990<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-022990** (BR85_TS9_TC8) - BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-022990** (BR85_TS9_TC8) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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
    "100",
    "102"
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
  "prior_outcome_basis": {
    "why": "the spec states no outcome this step needs from the one it follows"
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 403,
    "response_code": "1",
    "note": "Declined-All other transactions"
  }
}
```

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-022990.step1.return.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022990.step1.return.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "167642715012305911543586",
      "CardDiscretionaryBlockData": "767904228570048532255273416620855274872596397718600",
      "EncryptedPINBlockData": "DC4F87754668BBA89836E2A33D02C45FBBCF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "229901",
      "ApprovalNumber": "SHHKLJ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8295663103",
      "JobNumber": "8574584160",
      "DriverIdentificationNumber": "1860357676",
      "FleetEmployeeNumber": "0319033645",
      "License": "0910514736",
      "JobID": "271630075826",
      "Department": "368445340304",
      "CustomerData": "542474093205",
      "UserID": "473533867540",
      "VehicleID": "01863366",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-022990.step2.void-return.json](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_data/TD-TC-022990.step2.void-return.json>))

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
        "CardType": "053"
      },
      "AccountNumber": "167642715012305911543586",
      "CardDiscretionaryBlockData": "767904228570048532255273416620855274872596397718600",
      "EncryptedPINBlockData": "782431166134E580BB61D08D306BB88D1CBF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "229901",
      "ApprovalNumber": "2E8AR7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9179268349",
      "JobNumber": "9781369118",
      "DriverIdentificationNumber": "8562572180",
      "FleetEmployeeNumber": "9042578449",
      "License": "7998174750",
      "JobID": "817009262486",
      "Department": "372040580305",
      "CustomerData": "686971071497",
      "UserID": "701612158629",
      "VehicleID": "43364168",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wex_otr_fleet_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-022990 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 4 candidate(s) not reported: declared negative-test target (field)<br>• 12 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011751Z` · 2026-12-13 01:17 UTC
