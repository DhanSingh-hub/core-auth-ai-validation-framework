# Full-run-11_Dec - connectpay_debit (BR48 BUYPASS ATL105 ConnectPay Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/connectpay_debit](<../../../Full-run-11_Dec/connectpay_debit>) - BR `connectpay_debit` (BR48 BUYPASS ATL105 ConnectPay Debit, build `full-atl105-c418c5455b`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

183 TCs (162 positive / 21 negative; 87 multi-step) · 306 test data files · 87 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 183; **status_reasons:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180 (of 183 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 183 of these test cases (status_reasons: `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180).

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

Rules on 100%: 306/306 test data files and 183/183 test cases evaluated by 142 rules; AI review: 35/35 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**16 defects** (13 test data · 3 test design · 0 BR / scenario) in 183 test cases and 306 test data files; High 8 · Medium 7 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>183</td><td>279</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>122</td><td>186</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>91</td><td>94</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>27</td><td>27</td></tr>
<tr><td>5</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>6</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>7</td><td><code>D-PRG-007</code> Transaction type not supported for debit card processing</td><td>Test design defect</td><td>High</td><td>3</td><td>0</td></tr>
<tr><td>8</td><td><code>D-PRG-008</code> Time-out reversal of a debit completion</td><td>Test design defect</td><td>High</td><td>3</td><td>0</td></tr>
<tr><td>9</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>99</td><td>111</td></tr>
<tr><td>10</td><td><code>D-LIF-019</code> Debit void or completion sends full card discretionary (track) data</td><td>Test data defect</td><td>Medium</td><td>30</td><td>33</td></tr>
<tr><td>11</td><td><code>D-LIF-008</code> Follow-up POS entry mode does not persist from the original transaction</td><td>Test data defect</td><td>Medium</td><td>10</td><td>11</td></tr>
<tr><td>12</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>13</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>14</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>15</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>16</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>6</td><td>0</td></tr>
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

**183 test cases · 279 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180<br>**Example:** **TC-014705**<br>**Test case IDs:** TC-014705..TC-014707, TC-014709..TC-014713, TC-014715..TC-014716, TC-014723..TC-014741, TC-014744, TC-014746..TC-014752, TC-014754..TC-014758, TC-014760..TC-014761, TC-014768..TC-014783, TC-014785..TC-014786, TC-014788..TC-014791, TC-014793..TC-014797, TC-014799..TC-014800, TC-014807..TC-014823, TC-014825..TC-014826, TC-014828..TC-014845, TC-014847..TC-014888, TC-014890..TC-014907, TC-014909..TC-014919, TC-014921..TC-014922<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-014705** (BR48_TS1_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-014706 (BR48_TS1_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-014707 (BR48_TS1_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-014709 (BR48_TS1_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-014710 (BR48_TS1_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-014711 (BR48_TS1_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-014712 (BR48_TS1_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-014713 (BR48_TS1_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-014715 (BR48_TS1_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-014716 (BR48_TS1_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-014723 (BR48_TS1_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-014724 (BR48_TS1_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-014725 (BR48_TS1_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-014726 (BR48_TS1_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-014727 (BR48_TS1_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-014728 (BR48_TS1_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-014729 (BR48_TS1_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-014730 (BR48_TS1_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014731 (BR48_TS1_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-014732 (BR48_TS1_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014733 (BR48_TS1_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-014734 (BR48_TS1_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-014735 (BR48_TS1_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014736 (BR48_TS1_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-014737 (BR48_TS1_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-014738 (BR48_TS1_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-014739 (BR48_TS1_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014740 (BR48_TS1_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014741 (BR48_TS1_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014744 (BR48_TS1_TC30) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-014746 (BR48_TS1_TC31) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-014747 (BR48_TS1_TC32) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014748 (BR48_TS1_TC33) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-014749 (BR48_TS1_TC34) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-014750 (BR48_TS2_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014751 (BR48_TS2_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014752 (BR48_TS2_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014754 (BR48_TS2_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014755 (BR48_TS2_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014756 (BR48_TS2_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014757 (BR48_TS2_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014758 (BR48_TS2_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014760 (BR48_TS2_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014761 (BR48_TS2_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014768 (BR48_TS2_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014769 (BR48_TS2_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014770 (BR48_TS2_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014771 (BR48_TS2_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014772 (BR48_TS2_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014773 (BR48_TS2_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014774 (BR48_TS2_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014775 (BR48_TS2_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014776 (BR48_TS2_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014777 (BR48_TS2_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014778 (BR48_TS2_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014779 (BR48_TS2_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014780 (BR48_TS2_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014781 (BR48_TS2_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014782 (BR48_TS2_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014783 (BR48_TS2_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014785 (BR48_TS2_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014786 (BR48_TS2_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014788 (BR48_TS2_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014789 (BR48_TS3_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014790 (BR48_TS3_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014791 (BR48_TS3_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014793 (BR48_TS3_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014794 (BR48_TS3_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014795 (BR48_TS3_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014796 (BR48_TS3_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014797 (BR48_TS3_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014799 (BR48_TS3_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014800 (BR48_TS3_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014807 (BR48_TS3_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014808 (BR48_TS3_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014809 (BR48_TS3_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014810 (BR48_TS3_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-014811 (BR48_TS3_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014812 (BR48_TS3_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014813 (BR48_TS3_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014814 (BR48_TS3_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014815 (BR48_TS3_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014816 (BR48_TS3_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014817 (BR48_TS3_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014818 (BR48_TS3_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014819 (BR48_TS3_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014820 (BR48_TS3_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014821 (BR48_TS3_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014822 (BR48_TS3_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014823 (BR48_TS3_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014825 (BR48_TS3_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014826 (BR48_TS3_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014828 (BR48_TS3_TC30) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014829 (BR48_TS4_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-014830 (BR48_TS4_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-014831 (BR48_TS4_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-014832 (BR48_TS4_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-014833 (BR48_TS4_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-014834 (BR48_TS4_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014835 (BR48_TS4_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014836 (BR48_TS4_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014837 (BR48_TS4_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014838 (BR48_TS4_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014839 (BR48_TS4_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-014840 (BR48_TS4_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-014841 (BR48_TS4_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014842 (BR48_TS4_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-014843 (BR48_TS4_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014844 (BR48_TS4_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-014845 (BR48_TS4_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-014847 (BR48_TS5_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014848 (BR48_TS5_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014849 (BR48_TS5_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014850 (BR48_TS5_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014851 (BR48_TS5_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014852 (BR48_TS5_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014853 (BR48_TS5_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014854 (BR48_TS5_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014855 (BR48_TS5_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014856 (BR48_TS5_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014857 (BR48_TS5_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014858 (BR48_TS5_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014859 (BR48_TS5_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014860 (BR48_TS5_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014861 (BR48_TS5_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014862 (BR48_TS5_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014863 (BR48_TS5_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014864 (BR48_TS5_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014865 (BR48_TS6_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014866 (BR48_TS6_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014867 (BR48_TS6_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014868 (BR48_TS6_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014869 (BR48_TS6_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014870 (BR48_TS6_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014871 (BR48_TS6_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014872 (BR48_TS6_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014873 (BR48_TS6_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014874 (BR48_TS6_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014875 (BR48_TS6_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014876 (BR48_TS6_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014877 (BR48_TS6_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014878 (BR48_TS6_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014879 (BR48_TS6_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014880 (BR48_TS6_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014881 (BR48_TS6_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014882 (BR48_TS6_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014883 (BR48_TS7_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-014884 (BR48_TS7_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-014885 (BR48_TS7_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-014886 (BR48_TS7_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014887 (BR48_TS7_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014888 (BR48_TS7_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014890 (BR48_TS8_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014891 (BR48_TS8_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014892 (BR48_TS8_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014893 (BR48_TS8_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014894 (BR48_TS8_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014895 (BR48_TS8_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014896 (BR48_TS8_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014897 (BR48_TS9_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014898 (BR48_TS9_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014899 (BR48_TS9_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014900 (BR48_TS9_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014901 (BR48_TS9_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014902 (BR48_TS9_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014903 (BR48_TS9_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014904 (BR48_TS10_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-014905 (BR48_TS10_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-014906 (BR48_TS10_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-014907 (BR48_TS10_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014909 (BR48_TS11_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-014910 (BR48_TS11_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014911 (BR48_TS11_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014912 (BR48_TS11_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014913 (BR48_TS11_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014914 (BR48_TS12_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-014915 (BR48_TS12_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014916 (BR48_TS12_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014917 (BR48_TS12_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014918 (BR48_TS12_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014919 (BR48_TS6_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm)<br>• TC-014921 (BR48_TS4_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-014922 (BR48_TS4_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-014705** (BR48_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014705.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014705.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "576675389168728588030515",
      "CardDiscretionaryBlockData": "709258905853869650725305842494726288714992663548947",
      "EncryptedPINBlockData": "894BD414E403D3523126E05B58D0825176A2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147051",
      "ApprovalNumber": "PTTNZ2",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-014705.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014705.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 279 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>132</code></td><td>150</td><td>1</td><td>TC-014922</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-014919</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>146</code></td><td>164</td><td>1</td><td>TC-014921</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>6</td><td>TC-014734 (step 2), TC-014776 (step 2), TC-014816 (step 2), TC-014840 (step 2), TC-014858 (step 2), TC-014876 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>14</td><td>TC-014904, TC-014905, TC-014906, TC-014907, TC-014909, TC-014910, TC-014911, TC-014912, TC-014913, TC-014914, TC-014915, TC-014916, TC-014917, TC-014918</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>9</td><td>TC-014732 (step 2), TC-014733 (step 2), TC-014774 (step 2), TC-014775 (step 2), TC-014814 (step 2), TC-014815 (step 2), TC-014839 (step 2), TC-014857 (step 2), TC-014875 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>247</td><td>TC-014705, TC-014706, TC-014707, TC-014709, TC-014710, TC-014711, TC-014712, TC-014713, TC-014715, TC-014716, TC-014723, TC-014724, TC-014725, TC-014726, TC-014727, TC-014728, TC-014729, TC-014730, TC-014730 (step 2), TC-014731, TC-014731 (step 2), TC-014732, TC-014733, TC-014734, TC-014735, TC-014735 (step 2), TC-014735 (step 3), TC-014736, TC-014736 (step 2), TC-014736 (step 3), TC-014737, TC-014737 (step 2), TC-014738, TC-014738 (step 2), TC-014738 (step 3), TC-014738 (step 4), TC-014739, TC-014739 (step 2), TC-014740, TC-014740 (step 2), TC-014741, TC-014744, TC-014746, TC-014747, TC-014748, TC-014749, TC-014750, TC-014751, TC-014752, TC-014754, TC-014755, TC-014756, TC-014757, TC-014758, TC-014760, TC-014761, TC-014768, TC-014769, TC-014770, TC-014771, TC-014772, TC-014772 (step 2), TC-014773, TC-014773 (step 2), TC-014774, TC-014775, TC-014776, TC-014777, TC-014777 (step 2), TC-014777 (step 3), TC-014778, TC-014778 (step 2), TC-014778 (step 3), TC-014779, TC-014779 (step 2), TC-014780, TC-014780 (step 2), TC-014780 (step 3), TC-014780 (step 4), TC-014781, TC-014781 (step 2), TC-014782, TC-014782 (step 2), TC-014783, TC-014785, TC-014786, TC-014788, TC-014789, TC-014790, TC-014791, TC-014793, TC-014794, TC-014795, TC-014796, TC-014797, TC-014799, TC-014800, TC-014807, TC-014808, TC-014809, TC-014810, TC-014811, TC-014812, TC-014812 (step 2), TC-014813, TC-014813 (step 2), TC-014814, TC-014815, TC-014816, TC-014817, TC-014817 (step 2), TC-014817 (step 3), TC-014818, TC-014818 (step 2), TC-014818 (step 3), TC-014819, TC-014819 (step 2), TC-014820, TC-014820 (step 2), TC-014820 (step 3), TC-014820 (step 4), TC-014821, TC-014821 (step 2), TC-014822, TC-014822 (step 2), TC-014823, TC-014825, TC-014826, TC-014828, TC-014829, TC-014830, TC-014831, TC-014832, TC-014833, TC-014833 (step 2), TC-014834, TC-014834 (step 2), TC-014835, TC-014835 (step 2), TC-014835 (step 3), TC-014836, TC-014836 (step 2), TC-014836 (step 3), TC-014837, TC-014837 (step 2), TC-014838, TC-014838 (step 2), TC-014839, TC-014840, TC-014841, TC-014841 (step 2), TC-014841 (step 3), TC-014842, TC-014842 (step 2), TC-014843, TC-014843 (step 2), TC-014844, TC-014845, TC-014845 (step 2), TC-014847, TC-014848, TC-014849, TC-014850, TC-014851, TC-014851 (step 2), TC-014852, TC-014852 (step 2), TC-014853, TC-014853 (step 2), TC-014853 (step 3), TC-014854, TC-014854 (step 2), TC-014854 (step 3), TC-014855, TC-014855 (step 2), TC-014856, TC-014856 (step 2), TC-014857, TC-014858, TC-014859, TC-014859 (step 2), TC-014859 (step 3), TC-014860, TC-014860 (step 2), TC-014861, TC-014861 (step 2), TC-014862, TC-014863, TC-014863 (step 2), TC-014864, TC-014865, TC-014866, TC-014867, TC-014868, TC-014869, TC-014869 (step 2), TC-014870, TC-014870 (step 2), TC-014871, TC-014871 (step 2), TC-014871 (step 3), TC-014872, TC-014872 (step 2), TC-014872 (step 3), TC-014873, TC-014873 (step 2), TC-014874, TC-014874 (step 2), TC-014875, TC-014876, TC-014877, TC-014877 (step 2), TC-014877 (step 3), TC-014878, TC-014878 (step 2), TC-014879, TC-014879 (step 2), TC-014880, TC-014881, TC-014881 (step 2), TC-014882, TC-014883, TC-014884, TC-014885, TC-014886, TC-014886 (step 2), TC-014887, TC-014887 (step 2), TC-014888, TC-014890, TC-014891, TC-014892, TC-014893, TC-014893 (step 2), TC-014894, TC-014894 (step 2), TC-014895, TC-014896, TC-014897, TC-014898, TC-014899, TC-014900, TC-014900 (step 2), TC-014901, TC-014901 (step 2), TC-014902, TC-014903</td></tr></tbody></table>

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

**122 test cases · 186 test data files** (109 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 122 · `needs_client_input` 67 · `requires_review` 120<br>**Example:** **TC-014705**<br>**Test case IDs:** TC-014705..TC-014707, TC-014709..TC-014713, TC-014715..TC-014716, TC-014723..TC-014741, TC-014744, TC-014746..TC-014752, TC-014754..TC-014758, TC-014760..TC-014761, TC-014768..TC-014783, TC-014785..TC-014786, TC-014788, TC-014829..TC-014845, TC-014847..TC-014864, TC-014883..TC-014888, TC-014890..TC-014896, TC-014904..TC-014907, TC-014909..TC-014913, TC-014921..TC-014922<br>

<details><summary>All 122 test cases (ID - name)</summary>

• **TC-014705** (BR48_TS1_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-014706 (BR48_TS1_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-014707 (BR48_TS1_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-014709 (BR48_TS1_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-014710 (BR48_TS1_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-014711 (BR48_TS1_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-014712 (BR48_TS1_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-014713 (BR48_TS1_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-014715 (BR48_TS1_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-014716 (BR48_TS1_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-014723 (BR48_TS1_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-014724 (BR48_TS1_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-014725 (BR48_TS1_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-014726 (BR48_TS1_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-014727 (BR48_TS1_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-014728 (BR48_TS1_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-014729 (BR48_TS1_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-014730 (BR48_TS1_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014731 (BR48_TS1_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-014732 (BR48_TS1_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014733 (BR48_TS1_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-014734 (BR48_TS1_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-014735 (BR48_TS1_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014736 (BR48_TS1_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-014737 (BR48_TS1_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-014738 (BR48_TS1_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-014739 (BR48_TS1_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014740 (BR48_TS1_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014741 (BR48_TS1_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014744 (BR48_TS1_TC30) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-014746 (BR48_TS1_TC31) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-014747 (BR48_TS1_TC32) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014748 (BR48_TS1_TC33) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-014749 (BR48_TS1_TC34) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-014750 (BR48_TS2_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014751 (BR48_TS2_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014752 (BR48_TS2_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014754 (BR48_TS2_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014755 (BR48_TS2_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014756 (BR48_TS2_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014757 (BR48_TS2_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014758 (BR48_TS2_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014760 (BR48_TS2_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014761 (BR48_TS2_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014768 (BR48_TS2_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014769 (BR48_TS2_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014770 (BR48_TS2_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014771 (BR48_TS2_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014772 (BR48_TS2_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014773 (BR48_TS2_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014774 (BR48_TS2_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014775 (BR48_TS2_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014776 (BR48_TS2_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014777 (BR48_TS2_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014778 (BR48_TS2_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014779 (BR48_TS2_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014780 (BR48_TS2_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014781 (BR48_TS2_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014782 (BR48_TS2_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014783 (BR48_TS2_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014785 (BR48_TS2_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014786 (BR48_TS2_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014788 (BR48_TS2_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014829 (BR48_TS4_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-014830 (BR48_TS4_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-014831 (BR48_TS4_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-014832 (BR48_TS4_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-014833 (BR48_TS4_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-014834 (BR48_TS4_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014835 (BR48_TS4_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014836 (BR48_TS4_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014837 (BR48_TS4_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014838 (BR48_TS4_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014839 (BR48_TS4_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-014840 (BR48_TS4_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-014841 (BR48_TS4_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014842 (BR48_TS4_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-014843 (BR48_TS4_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014844 (BR48_TS4_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-014845 (BR48_TS4_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-014847 (BR48_TS5_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014848 (BR48_TS5_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014849 (BR48_TS5_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014850 (BR48_TS5_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014851 (BR48_TS5_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014852 (BR48_TS5_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014853 (BR48_TS5_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014854 (BR48_TS5_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014855 (BR48_TS5_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014856 (BR48_TS5_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014857 (BR48_TS5_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014858 (BR48_TS5_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014859 (BR48_TS5_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014860 (BR48_TS5_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014861 (BR48_TS5_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014862 (BR48_TS5_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014863 (BR48_TS5_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014864 (BR48_TS5_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014883 (BR48_TS7_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-014884 (BR48_TS7_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-014885 (BR48_TS7_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-014886 (BR48_TS7_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014887 (BR48_TS7_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014888 (BR48_TS7_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014890 (BR48_TS8_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014891 (BR48_TS8_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014892 (BR48_TS8_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014893 (BR48_TS8_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014894 (BR48_TS8_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014895 (BR48_TS8_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014896 (BR48_TS8_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014904 (BR48_TS10_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-014905 (BR48_TS10_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-014906 (BR48_TS10_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-014907 (BR48_TS10_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014909 (BR48_TS11_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-014910 (BR48_TS11_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014911 (BR48_TS11_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014912 (BR48_TS11_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014913 (BR48_TS11_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014921 (BR48_TS4_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-014922 (BR48_TS4_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-014705** (BR48_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014705.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014705.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "576675389168728588030515",
      "CardDiscretionaryBlockData": "709258905853869650725305842494726288714992663548947",  // ❌ ACTUAL "709258905853869650725305842494726288714992663548947" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "894BD414E403D3523126E05B58D0825176A2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147051",
      "ApprovalNumber": "PTTNZ2",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `709258905853869650725305842494726288714992663548947` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-014705.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014705.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 186 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>001808214509578753973893513997723013209567174007410</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014910</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>007607700419068085753259598806773722161664218946605</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014853, TC-014853 (step 2), TC-014853 (step 3)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>011549993458432114616033530000127300476861306055324</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014778, TC-014778 (step 2), TC-014778 (step 3)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>014073494118970614430131951778924157190167420946014</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-014780, TC-014780 (step 2), TC-014780 (step 3), TC-014780 (step 4)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>021367091613804628133416822421895751502800660192036</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014907</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>025196994998661059582929993207667553379503722484664</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014741</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>043546828289612806481394217508444613789912885756941</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014887, TC-014887 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>049108696099777530111919821515151718773441544529347</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014737, TC-014737 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>054745111026686465242302893311637463787043091276931</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014892</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>083083723640868464300102263613650543637379565134795</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014740, TC-014740 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>084684876336615812000677374643582911729872308260086</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014884</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>094198171069994457696237904994762418830381678228915</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014747</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>096388190518840742647420568851757153795775078638112</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014849</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>115005554623303288457454797658953670337419525205969</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014860, TC-014860 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>129268594920475301443927418104753025056417797025577</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014733, TC-014733 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>154519508395277453520493637093504477174835406934656</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014736, TC-014736 (step 2), TC-014736 (step 3)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>162506981992237991826286374587088175064650837476232</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014858 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>176078228333740993671474294142684513998326483683185</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014863, TC-014863 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>206792593836058527726605862913380383659224271178633</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014772, TC-014772 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>207600062410163578557677113668542852626245284602092</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014905</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>262157836932230390744086372495001376431821714174379</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014854, TC-014854 (step 2), TC-014854 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>265545955807791269652727074664364880352439692887732</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014752</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>269903834109323434092880620992652555748467709604241</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014829, TC-014832</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>310543676077012395862198944974533041212124413016663</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014890, TC-014896</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>322101600555136573347593948952244520002196409695965</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014730, TC-014730 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>322912917456167711416788500253435518371022061610003</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014886, TC-014886 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>330703109558353119456073274429058744651070981297701</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014883</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341185280901402868899764978754622933046271787429181</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014781, TC-014781 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>359233292276841946184672710645164853503386750970670</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014893, TC-014893 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>384281979921659723628257649724417670042656194659969</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014895</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>384399959873868054954881370449640275310790650299369</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014833, TC-014833 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>387670425222342457855771176849951123240416824970350</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014921</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>402571908968122660470060750127064575580860312131961</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014856, TC-014856 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>403502630430798957618282012810024080630477213912204</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014735, TC-014735 (step 2), TC-014735 (step 3)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>413098246070848985251496013143394840180222492636933</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014847, TC-014850, TC-014864</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426261854274359280268095221871582521665233966187125</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014732, TC-014732 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>441311270691670372529717679806528974624334304012996</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014858</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>441890136191053905859376685509191302307128450185409</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014775, TC-014775 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>471312406520748460587000176996345598430488912871144</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014891</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>475735884431857559346021561654830327021568262474331</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014783</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>476676500964534388575199709316502986154203833510669</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014706</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>479209594833210594961180517985705812289516836041613</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014751</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>483323329424278418772139556593247914159993270466185</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014779, TC-014779 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>486904316698649157835536029321322639829616899948415</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014839, TC-014839 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>528440004017226721871649093072679459708440796850220</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014776 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>529795551998019468466931762425591986785994626081071</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014859, TC-014859 (step 2), TC-014859 (step 3)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>537648045116546557807620607447830699921353333745022</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014731, TC-014731 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>546333221204826052979600168645980462895765930572672</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014834, TC-014834 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>607554088757421393360562865976803855035478709581620</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014862</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>620546253826915716927961674025311285645107795966124</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014748</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>626726787369828933421989813472203376363207875469668</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014774, TC-014774 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>632855508746542829162994688535832854453892498047177</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014830</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>649865628299643726199787192382887793223997629402799</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014707</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>658932754988377538829727223388755193651316492812443</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014911</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>664249106312840508338150392024154919334439448204833</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014912</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>678310679812452713304806970065656151384712586827911</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014861, TC-014861 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>679224747139155572006680767413527009870767122566128</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014840 (step 2)</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>681336027485538886783576065413278507753885439444681</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014848</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>689997988224500604552360757797121314614274795842147</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014734</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>692790985799049446548726453455021916357348681685694</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014776</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>699261951280174246022311768375323435196839279476884</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014838, TC-014838 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>706550305621962698308183976900662499928751796426281</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014782, TC-014782 (step 2)</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>709258905853869650725305842494726288714992663548947</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>17</td><td>TC-014705, TC-014709, TC-014710, TC-014711, TC-014712, TC-014713, TC-014715, TC-014716, TC-014723, TC-014724, TC-014725, TC-014726, TC-014727, TC-014728, TC-014729, TC-014744, TC-014746</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>712004259147040487577268645692816365543312637898402</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014922</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>718123291910916441468875365285882793038859007396930</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014888</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>735646447940955049642395829931235914074539316407606</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014749</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>755646070026594385794692796002085012246482503361249</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014835, TC-014835 (step 2), TC-014835 (step 3)</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>765067993611156600513203384182191018600032619291198</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014904</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>767952003364477764969347116423837697645832176511444</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014837, TC-014837 (step 2)</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>793041774615757000064513982649550098982259865178617</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014844</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>793075748002838076883576582320504213624181689880997</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014773, TC-014773 (step 2)</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>795495203239465126370651981567435660242529760505716</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014894, TC-014894 (step 2)</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>804909998148461760684001415269522782755059157132993</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014855, TC-014855 (step 2)</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807654134870008809253098757017539358715548044423766</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014777, TC-014777 (step 2), TC-014777 (step 3)</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>812466352722382341823831893601999682753140885552188</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014841, TC-014841 (step 2), TC-014841 (step 3)</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>814055344250060331860955189848743157385047342930244</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014851, TC-014851 (step 2)</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>815372941952667828465206822775842261492217105910415</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014831</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>823930317946403221214017912790729691447223633413390</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014734 (step 2)</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>832869845793035644665726741500789546178074112145116</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014906</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>835383128314431068297453109520790147049262192895022</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014852, TC-014852 (step 2)</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>836569571832129566836216298023674657471931030611277</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014843, TC-014843 (step 2)</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>836859235021066714368242075570970441606778108131774</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014840</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>850325772299759515254556992298382011752722070334452</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014845, TC-014845 (step 2)</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>851621770004162087043598979233322934670914573823816</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014842, TC-014842 (step 2)</td></tr><tr><td>85</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>901648962407569326504320648632041137437271294276164</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-014750, TC-014754, TC-014755, TC-014756, TC-014757, TC-014758, TC-014760, TC-014761, TC-014768, TC-014769, TC-014770, TC-014771, TC-014785, TC-014786, TC-014788</td></tr><tr><td>86</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>909556087788345068291564386957806428470453760349565</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014739, TC-014739 (step 2)</td></tr><tr><td>87</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>918011355674550078449229978068513011619200461678951</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-014885</td></tr><tr><td>88</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>927981387804083104213726055016482868085003333949336</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-014738, TC-014738 (step 2), TC-014738 (step 3), TC-014738 (step 4)</td></tr><tr><td>89</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>985967602064936294369815232959095868435843654474132</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014857, TC-014857 (step 2)</td></tr><tr><td>90</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>995280139519195300798158708737368710078273461065988</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-014836, TC-014836 (step 2), TC-014836 (step 3)</td></tr><tr><td>91</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>998518485063394259323007324782572581555469831180212</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-014909, TC-014913</td></tr></tbody></table>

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

**91 test cases · 94 test data files** (85 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 91 · `needs_client_input` 60 · `requires_review` 91<br>**Example:** **TC-014705**<br>**Test case IDs:** TC-014705..TC-014707, TC-014709..TC-014713, TC-014715..TC-014716, TC-014723..TC-014741, TC-014744, TC-014746..TC-014747, TC-014750..TC-014752, TC-014754..TC-014758, TC-014760..TC-014761, TC-014768..TC-014783, TC-014785..TC-014786, TC-014788..TC-014791, TC-014793..TC-014797, TC-014799..TC-014800, TC-014807..TC-014823, TC-014825..TC-014826, TC-014828<br>

<details><summary>All 91 test cases (ID - name)</summary>

• **TC-014705** (BR48_TS1_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-014706 (BR48_TS1_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-014707 (BR48_TS1_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-014709 (BR48_TS1_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-014710 (BR48_TS1_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-014711 (BR48_TS1_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-014712 (BR48_TS1_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-014713 (BR48_TS1_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-014715 (BR48_TS1_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-014716 (BR48_TS1_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-014723 (BR48_TS1_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-014724 (BR48_TS1_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-014725 (BR48_TS1_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-014726 (BR48_TS1_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-014727 (BR48_TS1_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-014728 (BR48_TS1_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-014729 (BR48_TS1_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-014730 (BR48_TS1_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014731 (BR48_TS1_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-014732 (BR48_TS1_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014733 (BR48_TS1_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-014734 (BR48_TS1_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-014735 (BR48_TS1_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014736 (BR48_TS1_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-014737 (BR48_TS1_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-014738 (BR48_TS1_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-014739 (BR48_TS1_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014740 (BR48_TS1_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014741 (BR48_TS1_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014744 (BR48_TS1_TC30) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-014746 (BR48_TS1_TC31) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-014747 (BR48_TS1_TC32) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014750 (BR48_TS2_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014751 (BR48_TS2_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014752 (BR48_TS2_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014754 (BR48_TS2_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014755 (BR48_TS2_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014756 (BR48_TS2_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014757 (BR48_TS2_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014758 (BR48_TS2_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014760 (BR48_TS2_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014761 (BR48_TS2_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014768 (BR48_TS2_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014769 (BR48_TS2_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014770 (BR48_TS2_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014771 (BR48_TS2_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014772 (BR48_TS2_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014773 (BR48_TS2_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014774 (BR48_TS2_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014775 (BR48_TS2_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014776 (BR48_TS2_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014777 (BR48_TS2_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014778 (BR48_TS2_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014779 (BR48_TS2_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014780 (BR48_TS2_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014781 (BR48_TS2_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014782 (BR48_TS2_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014783 (BR48_TS2_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014785 (BR48_TS2_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014786 (BR48_TS2_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014788 (BR48_TS2_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014789 (BR48_TS3_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-014790 (BR48_TS3_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014791 (BR48_TS3_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014793 (BR48_TS3_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-014794 (BR48_TS3_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014795 (BR48_TS3_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-014796 (BR48_TS3_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-014797 (BR48_TS3_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-014799 (BR48_TS3_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014800 (BR48_TS3_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-014807 (BR48_TS3_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-014808 (BR48_TS3_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-014809 (BR48_TS3_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-014810 (BR48_TS3_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-014811 (BR48_TS3_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-014812 (BR48_TS3_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014813 (BR48_TS3_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-014814 (BR48_TS3_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014815 (BR48_TS3_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-014816 (BR48_TS3_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014817 (BR48_TS3_TC21) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014818 (BR48_TS3_TC22) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-014819 (BR48_TS3_TC23) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-014820 (BR48_TS3_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-014821 (BR48_TS3_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014822 (BR48_TS3_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014823 (BR48_TS3_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014825 (BR48_TS3_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014826 (BR48_TS3_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014828 (BR48_TS3_TC30) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-014705** (BR48_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014705.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014705.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "576675389168728588030515",
      "CardDiscretionaryBlockData": "709258905853869650725305842494726288714992663548947",
      "EncryptedPINBlockData": "894BD414E403D3523126E05B58D0825176A2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147051",
      "ApprovalNumber": "PTTNZ2",  // ❌ ACTUAL "PTTNZ2" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `PTTNZ2` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-014705.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014705.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 94 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>13Y3BP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014782</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1THEQ8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014817</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>21K0NA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014775</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2HUUDJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014816</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2IRDAR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014812</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>39CFUD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014778</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5HLNCU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014738</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5K3QI6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014730</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5TUMUH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014736 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6DX7B8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014737</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>91DUNV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014779</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>97TUAC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014815</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9EHRN3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014731</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A1BH8S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014732</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A8QGCH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014813</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AB9P2Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014772</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AV83AN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014820</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BCICPR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014814</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C5PJCD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014776</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CIDNCZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014773</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F3F462</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-014789, TC-014790, TC-014791, TC-014793, TC-014794, TC-014795, TC-014796, TC-014797, TC-014799, TC-014800, TC-014807, TC-014808, TC-014809, TC-014810, TC-014811, TC-014825, TC-014826, TC-014828</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FKR7SX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014783</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GH62RQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014774</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HNDI6F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014823</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I3LHZR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014818 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J4AQTB</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-014750, TC-014751, TC-014752, TC-014754, TC-014755, TC-014756, TC-014757, TC-014758, TC-014760, TC-014761, TC-014768, TC-014769, TC-014770, TC-014771, TC-014785, TC-014786, TC-014788</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KQOR5N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014778 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LCNEZ3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014818</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LEASYI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014780</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P0NY5F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014740</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PP9Y60</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014735</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PTTNZ2</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-014705, TC-014706, TC-014707, TC-014709, TC-014710, TC-014711, TC-014712, TC-014713, TC-014715, TC-014716, TC-014723, TC-014724, TC-014725, TC-014726, TC-014727, TC-014728, TC-014729, TC-014744, TC-014746, TC-014747</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S2NSER</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014734</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S595NL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014822</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SAHSQF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014819</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U3TDFV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014733</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X9W4S1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014777</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XPXEDC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014741</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XU9DJP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014781</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XW115V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014821</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y2VDPG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014736</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y7M9CJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-014739</td></tr></tbody></table>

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

**27 test cases · 27 test data files** (27 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 17 · `requires_review` 27<br>**Example:** **TC-014739**<br>**Test case IDs:** TC-014739..TC-014741, TC-014781..TC-014783, TC-014821..TC-014823, TC-014842..TC-014844, TC-014860..TC-014862, TC-014878..TC-014880, TC-014887..TC-014888, TC-014894..TC-014895, TC-014901..TC-014902, TC-014907, TC-014912, TC-014917<br>

<details><summary>All 27 test cases (ID - name)</summary>

• **TC-014739** (BR48_TS1_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014740 (BR48_TS1_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014741 (BR48_TS1_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014781 (BR48_TS2_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014782 (BR48_TS2_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014783 (BR48_TS2_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014821 (BR48_TS3_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014822 (BR48_TS3_TC26) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014823 (BR48_TS3_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014842 (BR48_TS4_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-014843 (BR48_TS4_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014844 (BR48_TS4_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-014860 (BR48_TS5_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014861 (BR48_TS5_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014862 (BR48_TS5_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014878 (BR48_TS6_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014879 (BR48_TS6_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014880 (BR48_TS6_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014887 (BR48_TS7_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014888 (BR48_TS7_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014894 (BR48_TS8_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014895 (BR48_TS8_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014901 (BR48_TS9_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014902 (BR48_TS9_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014907 (BR48_TS10_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014912 (BR48_TS11_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014917 (BR48_TS12_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-014739** (BR48_TS1_TC27) · Positive · running_total<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014739.step1.purchase.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014739.step1.purchase.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "801014742665026912454641",
      "CardDiscretionaryBlockData": "909556087788345068291564386957806428470453760349565",
      "EncryptedPINBlockData": "0C15FEA4CF3257C744C310F4E28CFB899B32",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147391",
      "ApprovalNumber": "Y7M9CJ",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-014739.step2.reversal.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014739.step2.reversal.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "801014742665026912454641",
      "CardDiscretionaryBlockData": "909556087788345068291564386957806428470453760349565",
      "EncryptedPINBlockData": "E8DDAFF768FC3B5A0BDDDE0E637AFCA14B91",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147391",
      "ApprovalNumber": "YZU0TU",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-014739.step3.totals.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014739.step3.totals.json>))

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
      "HardwareVersion": "VKI7PRJY",
      "SoftwareVersion": "YBELHMMT",
      "FirmwareVersion": "J79OB99L",
      "SequenceNumber": "147392",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-014739.step3.totals.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014739.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 27 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>27</td><td>TC-014739 (step 3), TC-014740 (step 3), TC-014741 (step 2), TC-014781 (step 3), TC-014782 (step 3), TC-014783 (step 2), TC-014821 (step 3), TC-014822 (step 3), TC-014823 (step 2), TC-014842 (step 3), TC-014843 (step 3), TC-014844 (step 2), TC-014860 (step 3), TC-014861 (step 3), TC-014862 (step 2), TC-014878 (step 3), TC-014879 (step 3), TC-014880 (step 2), TC-014887 (step 3), TC-014888 (step 2), TC-014894 (step 3), TC-014895 (step 2), TC-014901 (step 3), TC-014902 (step 2), TC-014907 (step 2), TC-014912 (step 2), TC-014917 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 5: Variable Information Length is not the 3-digit length of its Variable Information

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-014746**<br>**Test case IDs:** TC-014746, TC-014788, TC-014828<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014746** (BR48_TS1_TC31) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-014788 (BR48_TS2_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-014828 (BR48_TS3_TC30) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-014746** (BR48_TS1_TC31) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014746.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014746.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "576675389168728588030515",
      "CardDiscretionaryBlockData": "709258905853869650725305842494726288714992663548947",
      "EncryptedPINBlockData": "894BD414E403D3523126E05B58D0825176A2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147461",
      "ApprovalNumber": "PTTNZ2",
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
          "VariableInformation": "8596"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-014746.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014746.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>3</td><td>TC-014746, TC-014788, TC-014828</td></tr></tbody></table>

</details>

---

## Defect 6: NFC Payment Tokenization Data Segment is sent without its Segment Type 123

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-014810**<br>**Test case IDs:** TC-014810<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-014810** (BR48_TS3_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-014810** (BR48_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014810.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014810.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "027774829425460506605146",
      "CardDiscretionaryBlockData": "474764612452320759804620963039857193713526556991759",
      "EncryptedPINBlockData": "71A831C94FA88F03617E9351EE44AD595919",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148101",
      "ApprovalNumber": "F3F462",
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
      "TokenPANSuffix": "5987",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-014810.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014810.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-014810</td></tr></tbody></table>

</details>

---

## Defect 7: Transaction type not supported for debit card processing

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-014747**<br>**Test case IDs:** TC-014747..TC-014749<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014747** (BR48_TS1_TC32) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014748 (BR48_TS1_TC33) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-014749 (BR48_TS1_TC34) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-007` · High

</td>
<td align="left" valign="top">

**Test cases for debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Debit test cases use Mail/Phone Purchase (6), Mail/Phone Authorization Only (B) and Account Verification (A), which 10.2.2 (p.97) does not list for debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following point-of-sale transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following customer-activated transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-014747** (BR48_TS1_TC32) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for debit card processing  [D-PRG-007]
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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-014747.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014747.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "104394834592996890728854",
      "CardDiscretionaryBlockData": "094198171069994457696237904994762418830381678228915",
      "EncryptedPINBlockData": "8DC235856E60334686B26F6136D93FF05706",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147471",
      "ApprovalNumber": "PTTNZ2",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/connectpay_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-014747</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-014749</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-014748</td></tr></tbody></table>

</details>

---

## Defect 8: Time-out reversal of a debit completion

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-014836**<br>**Test case IDs:** TC-014836, TC-014854, TC-014872<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014836** (BR48_TS4_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014854 (BR48_TS5_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014872 (BR48_TS6_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-008` · High

</td>
<td align="left" valign="top">

**Debit test cases do not send a Time-out Reversal for a debit Completion.**<br><br>**Why this is a defect:** 2026-5 notes that a Time-out Reversal for a debit Completion transaction is not supported.<br><br>**Effect:** The flow tests a transaction the platform does not support; its outcome cannot be verified.<br><br>**Fix:** Remove the time-out reversal leg after the completion (or redesign as a negative test).<br><br>**Review:** ❌ confirmed - Debit flows send a Time-out Reversal of a Completion, which p.97 states is not supported.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-014836** (BR48_TS4_TC10) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 timeout_reversal (Transaction Type Z, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/2):**

```jsonc
{
  "step": 3,
  "category": "TIMEOUT_REVERSAL",
  "category_label": "Time-out Reversal",
  "role": "timeout_reversal",
  "message": "Time-out Reversal",
  "code": "Z",  // ❌ ACTUAL "Z" → ✅ EXPECTED: no Time-out Reversal of a debit Completion  [D-PRG-008]
  "prompt_code": null,
  "entry_code": "90",
  "of": 2,
  "links": "gen:PURCHASE>TIMEOUT_REVERSAL",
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
      "source_rule_id": "BR-40-9",
      "source_page": 40,
      "rule": "The Sequence Number of a TOR must be the same as the Sequence Number of the financial transaction being reversed.",
      "source_rule_ids": [
        "BR-40-9",
        "BR-45-4"
      ],
      "from_step": 2
    },
    {
      "type": "carry_request_field",
      "element_name": "Terminal Identifier",
      "source_rule_id": "BR-40-5",
      "source_page": 40,
      "rule": "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR.",
      "source_rule_ids": [
        "BR-40-5",
        "BR-45-1"
      ],
      "from_step": 2
    },
    {
      "type": "amount_relation",
      "element_name": "Nonfuel Amount",
      "source_rule_id": "BR-84-8",
      "source_page": 84,
      "rule": "Plan v7 W2: p.84 'The amount in a TOR request must be the amount requested in the original transaction'.",
      "relation": "equal",
      "source_rule_ids": [
        "BR-84-8"
      ],
      "from_step": 2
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
  "requires_prior_outcome": "no_response",
  "prior_outcome_basis": {
    "rule_id": "BR-43-3",
    "why": "a fault rule of its section that is not verified triggers it (SME)",
    "undecided": true
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-014836.step1.auth-only.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014836.step1.auth-only.json>))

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
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "774560402602913560671476",
      "CardDiscretionaryBlockData": "995280139519195300798158708737368710078273461065988",
      "EncryptedPINBlockData": "68931F74F2E16C5C2B5C09B712A31BABE201",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148361",
      "ApprovalNumber": "IOAA6E",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-014836.step2.completion.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014836.step2.completion.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "774560402602913560671476",
      "CardDiscretionaryBlockData": "995280139519195300798158708737368710078273461065988",
      "EncryptedPINBlockData": "CC4CC24E6A69A7CDD6954550025AFFC90221",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148361",
      "ApprovalNumber": "CAW96L",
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

<br>**Step 3 - timeout_reversal - Financial Transaction Request** ([TD-TC-014836.step3.timeout-reversal.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014836.step3.timeout-reversal.json>))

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
        "TransactionType": "Z",
        "CardType": "011"
      },
      "AccountNumber": "774560402602913560671476",
      "CardDiscretionaryBlockData": "995280139519195300798158708737368710078273461065988",
      "EncryptedPINBlockData": "539E57ED1680C77F22FCA0DE235B984B5AE3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148361",
      "ApprovalNumber": "3LF400",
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

**What is wrong:** `/tx_legs/2/code`<br>• **Actual** = `Z` ❌<br>• **Expected** = no Time-out Reversal of a debit Completion ✅<br>• **Note**: step 3 time-out reverses the completion at step 2<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/connectpay_debit/test_cases/test_cases.jsonl>) → `/tx_legs/2/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/2/code</code></td><td><code>Z</code></td><td>no Time-out Reversal of a debit Completion</td><td>3</td><td>TC-014836, TC-014854, TC-014872</td></tr></tbody></table>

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

**99 test cases · 111 test data files** (87 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 99 · `needs_client_input` 72 · `requires_review` 99<br>**Example:** **TC-014829**<br>**Test case IDs:** TC-014730, TC-014732, TC-014739, TC-014747..TC-014749, TC-014772, TC-014774, TC-014781, TC-014812, TC-014814, TC-014821, TC-014829..TC-014845, TC-014847..TC-014888, TC-014890..TC-014907, TC-014909..TC-014918<br>

<details><summary>All 99 test cases (ID - name)</summary>

• TC-014730 (BR48_TS1_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014732 (BR48_TS1_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014739 (BR48_TS1_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014747 (BR48_TS1_TC32) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-014748 (BR48_TS1_TC33) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-014749 (BR48_TS1_TC34) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-014772 (BR48_TS2_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014774 (BR48_TS2_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014781 (BR48_TS2_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014812 (BR48_TS3_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014814 (BR48_TS3_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014821 (BR48_TS3_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-014829** (BR48_TS4_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-014830 (BR48_TS4_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-014831 (BR48_TS4_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-014832 (BR48_TS4_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-014833 (BR48_TS4_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-014834 (BR48_TS4_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014835 (BR48_TS4_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014836 (BR48_TS4_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014837 (BR48_TS4_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014838 (BR48_TS4_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014839 (BR48_TS4_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-014840 (BR48_TS4_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-014841 (BR48_TS4_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-014842 (BR48_TS4_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-014843 (BR48_TS4_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014844 (BR48_TS4_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-014845 (BR48_TS4_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-014847 (BR48_TS5_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014848 (BR48_TS5_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014849 (BR48_TS5_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014850 (BR48_TS5_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014851 (BR48_TS5_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014852 (BR48_TS5_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014853 (BR48_TS5_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014854 (BR48_TS5_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014855 (BR48_TS5_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014856 (BR48_TS5_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014857 (BR48_TS5_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014858 (BR48_TS5_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014859 (BR48_TS5_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014860 (BR48_TS5_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014861 (BR48_TS5_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014862 (BR48_TS5_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014863 (BR48_TS5_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014864 (BR48_TS5_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014865 (BR48_TS6_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-014866 (BR48_TS6_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014867 (BR48_TS6_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014868 (BR48_TS6_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-014869 (BR48_TS6_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-014870 (BR48_TS6_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014871 (BR48_TS6_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014872 (BR48_TS6_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014873 (BR48_TS6_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014874 (BR48_TS6_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014875 (BR48_TS6_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-014876 (BR48_TS6_TC13) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-014877 (BR48_TS6_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-014878 (BR48_TS6_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014879 (BR48_TS6_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014880 (BR48_TS6_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014881 (BR48_TS6_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014882 (BR48_TS6_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014883 (BR48_TS7_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-014884 (BR48_TS7_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-014885 (BR48_TS7_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-014886 (BR48_TS7_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014887 (BR48_TS7_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014888 (BR48_TS7_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014890 (BR48_TS8_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014891 (BR48_TS8_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014892 (BR48_TS8_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014893 (BR48_TS8_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014894 (BR48_TS8_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014895 (BR48_TS8_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014896 (BR48_TS8_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014897 (BR48_TS9_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014898 (BR48_TS9_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014899 (BR48_TS9_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014900 (BR48_TS9_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014901 (BR48_TS9_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014902 (BR48_TS9_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014903 (BR48_TS9_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014904 (BR48_TS10_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-014905 (BR48_TS10_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-014906 (BR48_TS10_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-014907 (BR48_TS10_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014909 (BR48_TS11_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-014910 (BR48_TS11_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014911 (BR48_TS11_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014912 (BR48_TS11_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014913 (BR48_TS11_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014914 (BR48_TS12_TC1) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-014915 (BR48_TS12_TC2) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014916 (BR48_TS12_TC3) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014917 (BR48_TS12_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014918 (BR48_TS12_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-014829** (BR48_TS4_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-014829.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014829.json>))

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
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "246096267295706029266472",
      "CardDiscretionaryBlockData": "269903834109323434092880620992652555748467709604241",
      "EncryptedPINBlockData": "F0489E10751E60E22E9A8E487C0FB8F42669",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148291",
      "ApprovalNumber": "U1Z86Q",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-014829.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014829.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 111 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>111</td><td>TC-014730 (step 2), TC-014732 (step 2), TC-014739 (step 2), TC-014747, TC-014748, TC-014749, TC-014772 (step 2), TC-014774 (step 2), TC-014781 (step 2), TC-014812 (step 2), TC-014814 (step 2), TC-014821 (step 2), TC-014829, TC-014830, TC-014831, TC-014832, TC-014833, TC-014834, TC-014835, TC-014835 (step 3), TC-014836, TC-014837, TC-014838, TC-014839, TC-014840, TC-014840 (step 2), TC-014841, TC-014842, TC-014843, TC-014844, TC-014845, TC-014847, TC-014848, TC-014849, TC-014850, TC-014851, TC-014852, TC-014853, TC-014853 (step 3), TC-014854, TC-014855, TC-014856, TC-014857, TC-014858, TC-014858 (step 2), TC-014859, TC-014860, TC-014861, TC-014862, TC-014863, TC-014864, TC-014865, TC-014866, TC-014867, TC-014868, TC-014869, TC-014870, TC-014871, TC-014871 (step 3), TC-014872, TC-014873, TC-014874, TC-014875, TC-014876, TC-014876 (step 2), TC-014877, TC-014878, TC-014879, TC-014880, TC-014881, TC-014882, TC-014883, TC-014884, TC-014885, TC-014886, TC-014886 (step 2), TC-014887, TC-014887 (step 2), TC-014888, TC-014890, TC-014891, TC-014892, TC-014893, TC-014893 (step 2), TC-014894, TC-014894 (step 2), TC-014895, TC-014896, TC-014897, TC-014898, TC-014899, TC-014900, TC-014900 (step 2), TC-014901, TC-014901 (step 2), TC-014902, TC-014903, TC-014904, TC-014905, TC-014906, TC-014907, TC-014909, TC-014910, TC-014911, TC-014912, TC-014913, TC-014914, TC-014915, TC-014916, TC-014917, TC-014918</td></tr></tbody></table>

</details>

---

## Defect 10: Debit void or completion sends full card discretionary (track) data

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

**30 test cases · 33 test data files** (27 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 30 · `needs_client_input` 16 · `requires_review` 30<br>**Example:** **TC-014834**<br>**Test case IDs:** TC-014730, TC-014732, TC-014739, TC-014772, TC-014774, TC-014781, TC-014812, TC-014814, TC-014821, TC-014834..TC-014838, TC-014843, TC-014845, TC-014852..TC-014856, TC-014861, TC-014863, TC-014870..TC-014874, TC-014879, TC-014881<br>

<details><summary>All 30 test cases (ID - name)</summary>

• TC-014730 (BR48_TS1_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014732 (BR48_TS1_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014739 (BR48_TS1_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-014772 (BR48_TS2_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014774 (BR48_TS2_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014781 (BR48_TS2_TC24) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014812 (BR48_TS3_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-014814 (BR48_TS3_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-014821 (BR48_TS3_TC25) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-014834** (BR48_TS4_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014835 (BR48_TS4_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014836 (BR48_TS4_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014837 (BR48_TS4_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014838 (BR48_TS4_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014843 (BR48_TS4_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014845 (BR48_TS4_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-014852 (BR48_TS5_TC6) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014853 (BR48_TS5_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014854 (BR48_TS5_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014855 (BR48_TS5_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014856 (BR48_TS5_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014861 (BR48_TS5_TC15) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014863 (BR48_TS5_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-014870 (BR48_TS6_TC7) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-014871 (BR48_TS6_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014872 (BR48_TS6_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-014873 (BR48_TS6_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-014874 (BR48_TS6_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-014879 (BR48_TS6_TC16) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014881 (BR48_TS6_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-019` · Medium

</td>
<td align="left" valign="top">

**A debit void or completion carries only the Account Number and the 4-digit expiration date, not the full track data.**<br><br>**Why this is a defect:** 2026-5 Appendix J states that previously authorized credit and debit transactions (voids and completions) can only pass the account number and expiration date.<br><br>**Effect:** Full track data is stored and resent against debit authorizer regulatory requirements.<br><br>**Fix:** Send only the 4-digit expiration date (YYMM) in Card Discretionary Block Data on debit voids and completions.<br><br>**Review:** ❌ confirmed - Debit voids/reversals and completions send 51 characters of card discretionary data although Appendix J (p.638) allows only the account number and expiration date.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-014834** (BR48_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-014834.step1.auth-only.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014834.step1.auth-only.json>))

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
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "052425336845448378160039",
      "CardDiscretionaryBlockData": "546333221204826052979600168645980462895765930572672",
      "EncryptedPINBlockData": "9BC0E4808F6D37F87BAAB654B701AFD47425",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148341",
      "ApprovalNumber": "AH3XYG",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-014834.step2.completion.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014834.step2.completion.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "052425336845448378160039",
      "CardDiscretionaryBlockData": "546333221204826052979600168645980462895765930572672",  // ❌ ACTUAL "546333221204826052979600168645980462895765930572672" → ✅ EXPECTED: 5463  [D-LIF-019]
      "EncryptedPINBlockData": "AACDFF76866B82904520D81A5E7B07129372",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148341",
      "ApprovalNumber": "CDRPPP",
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

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `546333221204826052979600168645980462895765930572672` ❌<br>• **Expected** = the 4-digit expiration date only (YYMM) ✅<br>• **Corrected value** = `5463`<br>• **Note**: completion at step 2: 51 characters of card discretionary data<br><br>**Check by hand:** [TD-TC-014834.step2.completion.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014834.step2.completion.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 33 occurrences of D-LIF-019 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>007607700419068085753259598806773722161664218946605</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-014853 (step 2), TC-014853 (step 3)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>114355899692771894913632282262071791006332191239658</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014874 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>156757752939462853504626675292200754707788603880802</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014872 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>176078228333740993671474294142684513998326483683185</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014863 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>206792593836058527726605862913380383659224271178633</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014772 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>257504515906427344340573370301916956232801413874559</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014870 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>262157836932230390744086372495001376431821714174379</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014854 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>322101600555136573347593948952244520002196409695965</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014730 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341185280901402868899764978754622933046271787429181</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014781 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>402571908968122660470060750127064575580860312131961</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014856 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426261854274359280268095221871582521665233966187125</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014732 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>438814491068016102446539223702048757035504157112604</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-014871 (step 2), TC-014871 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>486060622341180653592363694628439669079911016463544</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014812 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>502903089568478852305205204447540849817818046587657</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014821 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>546333221204826052979600168645980462895765930572672</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014834 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>626726787369828933421989813472203376363207875469668</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014774 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>678310679812452713304806970065656151384712586827911</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014861 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>689788576351899728753292343305694892072022221365987</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014814 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>699261951280174246022311768375323435196839279476884</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014838 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>732546069948027523873716719265177816465050767599705</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014881 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>755646070026594385794692796002085012246482503361249</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-014835 (step 2), TC-014835 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>767952003364477764969347116423837697645832176511444</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014837 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>804909998148461760684001415269522782755059157132993</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014855 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>835383128314431068297453109520790147049262192895022</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014852 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>836569571832129566836216298023674657471931030611277</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014843 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>850325772299759515254556992298382011752722070334452</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014845 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>856146747629219264075177403979201178955685611521374</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014879 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>890225079587245616774296170797542065257940396015729</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014873 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>909556087788345068291564386957806428470453760349565</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014739 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>995280139519195300798158708737368710078273461065988</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-014836 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 11: Follow-up POS entry mode does not persist from the original transaction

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-014834**<br>**Test case IDs:** TC-014730, TC-014732, TC-014739, TC-014834..TC-014838, TC-014843, TC-014845<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-014730 (BR48_TS1_TC18) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-014732 (BR48_TS1_TC20) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-014739 (BR48_TS1_TC27) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-014834** (BR48_TS4_TC8) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-014835 (BR48_TS4_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014836 (BR48_TS4_TC10) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-014837 (BR48_TS4_TC11) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-014838 (BR48_TS4_TC12) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-014843 (BR48_TS4_TC17) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-014845 (BR48_TS4_TC19) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-014834** (BR48_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-014834.step1.auth-only.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014834.step1.auth-only.json>))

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
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "052425336845448378160039",
      "CardDiscretionaryBlockData": "546333221204826052979600168645980462895765930572672",
      "EncryptedPINBlockData": "9BC0E4808F6D37F87BAAB654B701AFD47425",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148341",
      "ApprovalNumber": "AH3XYG",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-014834.step2.completion.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014834.step2.completion.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "052425336845448378160039",
      "CardDiscretionaryBlockData": "546333221204826052979600168645980462895765930572672",
      "EncryptedPINBlockData": "AACDFF76866B82904520D81A5E7B07129372",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148341",
      "ApprovalNumber": "CDRPPP",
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
          "VariableInformation": "901"  // ❌ ACTUAL "901" → ✅ EXPECTED: 021  [D-LIF-008]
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-014834.step2.completion.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014834.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-014730 (step 2), TC-014732 (step 2), TC-014739 (step 2), TC-014834 (step 2), TC-014835 (step 2), TC-014835 (step 3), TC-014836 (step 2), TC-014837 (step 2), TC-014838 (step 2), TC-014843 (step 2), TC-014845 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-014715**<br>**Test case IDs:** TC-014715, TC-014760, TC-014799<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014715** (BR48_TS1_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-014760 (BR48_TS2_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-014799 (BR48_TS3_TC9) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-014715** (BR48_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014715.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014715.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "576675389168728588030515",
      "CardDiscretionaryBlockData": "709258905853869650725305842494726288714992663548947",
      "EncryptedPINBlockData": "894BD414E403D3523126E05B58D0825176A2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147151",
      "ApprovalNumber": "PTTNZ2",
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
          "VariableInformation": "23994257"  // ❌ ACTUAL "23994257" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `23994257` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '23994257' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-014715.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014715.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>23994257</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-014715</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>33206752</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-014799</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>89467975</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-014760</td></tr></tbody></table>

</details>

---

## Defect 13: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-014744**<br>**Test case IDs:** TC-014744, TC-014786, TC-014826<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014744** (BR48_TS1_TC30) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-014786 (BR48_TS2_TC28) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-014826 (BR48_TS3_TC29) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-014744** (BR48_TS1_TC30) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014744.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014744.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "576675389168728588030515",
      "CardDiscretionaryBlockData": "709258905853869650725305842494726288714992663548947",
      "EncryptedPINBlockData": "894BD414E403D3523126E05B58D0825176A2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147441",
      "ApprovalNumber": "PTTNZ2",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-014744.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014744.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-014744, TC-014786, TC-014826</td></tr></tbody></table>

</details>

---

## Defect 14: Partial Approval Indicator in Table 009 contradicts Element 121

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-014710**<br>**Test case IDs:** TC-014710, TC-014755, TC-014794<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-014710** (BR48_TS1_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-014755 (BR48_TS2_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-014794 (BR48_TS3_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-014710** (BR48_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014710.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014710.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "576675389168728588030515",
      "CardDiscretionaryBlockData": "709258905853869650725305842494726288714992663548947",
      "EncryptedPINBlockData": "894BD414E403D3523126E05B58D0825176A2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "147101",
      "ApprovalNumber": "PTTNZ2",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-014710.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014710.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>3</td><td>TC-014710, TC-014755, TC-014794</td></tr></tbody></table>

</details>

---

## Defect 15: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-014810**<br>**Test case IDs:** TC-014810<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-014810** (BR48_TS3_TC14) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-014810** (BR48_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-014810.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014810.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "027774829425460506605146",
      "CardDiscretionaryBlockData": "474764612452320759804620963039857193713526556991759",
      "EncryptedPINBlockData": "71A831C94FA88F03617E9351EE44AD595919",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148101",
      "ApprovalNumber": "F3F462",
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
      "TokenPANSuffix": "5987",  // ❌ ACTUAL "5987" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `5987` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-014810.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014810.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>5987</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-014810</td></tr></tbody></table>

</details>

---

## Defect 16: Step message label does not match the transaction actually sent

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

16

</td>
<td align="left" valign="top">

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 4 · `requires_review` 6<br>**Example:** **TC-014886**<br>**Test case IDs:** TC-014886..TC-014887, TC-014893..TC-014894, TC-014900..TC-014901<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-014886** (BR48_TS7_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014887 (BR48_TS7_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014893 (BR48_TS8_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014894 (BR48_TS8_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014900 (BR48_TS9_TC4) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014901 (BR48_TS9_TC5) - BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-014886** (BR48_TS7_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 ConnectPay Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-014886.step1.return.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014886.step1.return.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "425775456203863878825991",
      "CardDiscretionaryBlockData": "322912917456167711416788500253435518371022061610003",
      "EncryptedPINBlockData": "9D7DF6F853C52E52DDB47206B340298BF162",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148861",
      "ApprovalNumber": "797YZR",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-014886.step2.void-return.json](<../../../Full-run-11_Dec/connectpay_debit/test_data/TD-TC-014886.step2.void-return.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "425775456203863878825991",
      "CardDiscretionaryBlockData": "322912917456167711416788500253435518371022061610003",
      "EncryptedPINBlockData": "CF9E6C6A402C4AEDFF80854A0BAA192B2325",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "148861",
      "ApprovalNumber": "1TWC8Z",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/connectpay_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>6</td><td>TC-014886 (step 2), TC-014887 (step 2), TC-014893 (step 2), TC-014894 (step 2), TC-014900 (step 2), TC-014901 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011447Z` · 2026-12-13 01:14 UTC
