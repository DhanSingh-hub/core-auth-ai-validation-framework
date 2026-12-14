# Full-run-11_Dec - wells_fargo_direct_debit (BR50 BUYPASS ATL105 Wells Fargo Direct Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/wells_fargo_direct_debit](<../../../Full-run-11_Dec/wells_fargo_direct_debit>) - BR `wells_fargo_direct_debit` (BR50 BUYPASS ATL105 Wells Fargo Direct Debit, build `full-atl105-39e7881639`), validated only from this run's own files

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

**183 test cases · 279 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180<br>**Example:** **TC-015000**<br>**Test case IDs:** TC-015000..TC-015002, TC-015004..TC-015008, TC-015010..TC-015011, TC-015018..TC-015036, TC-015039, TC-015041..TC-015047, TC-015049..TC-015053, TC-015055..TC-015056, TC-015063..TC-015078, TC-015080..TC-015081, TC-015083..TC-015086, TC-015088..TC-015092, TC-015094..TC-015095, TC-015102..TC-015118, TC-015120..TC-015121, TC-015123..TC-015140, TC-015142..TC-015183, TC-015185..TC-015202, TC-015204..TC-015214, TC-015216..TC-015217<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-015000** (BR50_TS1_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015001 (BR50_TS1_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015002 (BR50_TS1_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015004 (BR50_TS1_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015005 (BR50_TS1_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015006 (BR50_TS1_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015007 (BR50_TS1_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015008 (BR50_TS1_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015010 (BR50_TS1_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015011 (BR50_TS1_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015018 (BR50_TS1_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015019 (BR50_TS1_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015020 (BR50_TS1_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015021 (BR50_TS1_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015022 (BR50_TS1_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015023 (BR50_TS1_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015024 (BR50_TS1_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-015025 (BR50_TS1_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015026 (BR50_TS1_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015027 (BR50_TS1_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015028 (BR50_TS1_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015029 (BR50_TS1_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015030 (BR50_TS1_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015031 (BR50_TS1_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015032 (BR50_TS1_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015033 (BR50_TS1_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015034 (BR50_TS1_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015035 (BR50_TS1_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015036 (BR50_TS1_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015039 (BR50_TS1_TC30) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015041 (BR50_TS1_TC31) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015042 (BR50_TS1_TC32) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015043 (BR50_TS1_TC33) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015044 (BR50_TS1_TC34) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015045 (BR50_TS2_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015046 (BR50_TS2_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015047 (BR50_TS2_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015049 (BR50_TS2_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015050 (BR50_TS2_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015051 (BR50_TS2_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015052 (BR50_TS2_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015053 (BR50_TS2_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015055 (BR50_TS2_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015056 (BR50_TS2_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015063 (BR50_TS2_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015064 (BR50_TS2_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015065 (BR50_TS2_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015066 (BR50_TS2_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015067 (BR50_TS2_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015068 (BR50_TS2_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015069 (BR50_TS2_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015070 (BR50_TS2_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015071 (BR50_TS2_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015072 (BR50_TS2_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015073 (BR50_TS2_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015074 (BR50_TS2_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015075 (BR50_TS2_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015076 (BR50_TS2_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015077 (BR50_TS2_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015078 (BR50_TS2_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015080 (BR50_TS2_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015081 (BR50_TS2_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015083 (BR50_TS2_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015084 (BR50_TS3_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015085 (BR50_TS3_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015086 (BR50_TS3_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015088 (BR50_TS3_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015089 (BR50_TS3_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015090 (BR50_TS3_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015091 (BR50_TS3_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015092 (BR50_TS3_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015094 (BR50_TS3_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015095 (BR50_TS3_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015102 (BR50_TS3_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015103 (BR50_TS3_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015104 (BR50_TS3_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015105 (BR50_TS3_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015106 (BR50_TS3_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015107 (BR50_TS3_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015108 (BR50_TS3_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015109 (BR50_TS3_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015110 (BR50_TS3_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015111 (BR50_TS3_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015112 (BR50_TS3_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015113 (BR50_TS3_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015114 (BR50_TS3_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015115 (BR50_TS3_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015116 (BR50_TS3_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015117 (BR50_TS3_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015118 (BR50_TS3_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015120 (BR50_TS3_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015121 (BR50_TS3_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015123 (BR50_TS3_TC30) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015124 (BR50_TS4_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015125 (BR50_TS4_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015126 (BR50_TS4_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015127 (BR50_TS4_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015128 (BR50_TS4_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015129 (BR50_TS4_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015130 (BR50_TS4_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015131 (BR50_TS4_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015132 (BR50_TS4_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015133 (BR50_TS4_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015134 (BR50_TS4_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015135 (BR50_TS4_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015136 (BR50_TS4_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015137 (BR50_TS4_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015138 (BR50_TS4_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015139 (BR50_TS4_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015140 (BR50_TS4_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015142 (BR50_TS5_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015143 (BR50_TS5_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015144 (BR50_TS5_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015145 (BR50_TS5_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015146 (BR50_TS5_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015147 (BR50_TS5_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015148 (BR50_TS5_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015149 (BR50_TS5_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015150 (BR50_TS5_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015151 (BR50_TS5_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015152 (BR50_TS5_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-015153 (BR50_TS5_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015154 (BR50_TS5_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015155 (BR50_TS5_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015156 (BR50_TS5_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015157 (BR50_TS5_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015158 (BR50_TS5_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015159 (BR50_TS5_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015160 (BR50_TS6_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015161 (BR50_TS6_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015162 (BR50_TS6_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015163 (BR50_TS6_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015164 (BR50_TS6_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015165 (BR50_TS6_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015166 (BR50_TS6_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015167 (BR50_TS6_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015168 (BR50_TS6_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015169 (BR50_TS6_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015170 (BR50_TS6_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-015171 (BR50_TS6_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015172 (BR50_TS6_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015173 (BR50_TS6_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015174 (BR50_TS6_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015175 (BR50_TS6_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015176 (BR50_TS6_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015177 (BR50_TS6_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015178 (BR50_TS7_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-015179 (BR50_TS7_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-015180 (BR50_TS7_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-015181 (BR50_TS7_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-015182 (BR50_TS7_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015183 (BR50_TS7_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015185 (BR50_TS8_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015186 (BR50_TS8_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015187 (BR50_TS8_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015188 (BR50_TS8_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-015189 (BR50_TS8_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015190 (BR50_TS8_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015191 (BR50_TS8_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015192 (BR50_TS9_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015193 (BR50_TS9_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015194 (BR50_TS9_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015195 (BR50_TS9_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-015196 (BR50_TS9_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015197 (BR50_TS9_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015198 (BR50_TS9_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015199 (BR50_TS10_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-015200 (BR50_TS10_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-015201 (BR50_TS10_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-015202 (BR50_TS10_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015204 (BR50_TS11_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-015205 (BR50_TS11_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-015206 (BR50_TS11_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-015207 (BR50_TS11_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015208 (BR50_TS11_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015209 (BR50_TS12_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-015210 (BR50_TS12_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-015211 (BR50_TS12_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-015212 (BR50_TS12_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015213 (BR50_TS12_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015214 (BR50_TS6_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm)<br>• TC-015216 (BR50_TS4_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-015217 (BR50_TS4_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-015000** (BR50_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015000.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015000.json>))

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
      "AccountNumber": "739944794608544656344698",
      "CardDiscretionaryBlockData": "596856687537018720144586811190150717298724533600508",
      "EncryptedPINBlockData": "9387ED5DC2CC2F1D69017E5C2361D760833A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150001",
      "ApprovalNumber": "ERZU2U",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-015000.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015000.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 279 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>132</code></td><td>150</td><td>1</td><td>TC-015217</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-015214</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>146</code></td><td>164</td><td>1</td><td>TC-015216</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>6</td><td>TC-015029 (step 2), TC-015071 (step 2), TC-015111 (step 2), TC-015135 (step 2), TC-015153 (step 2), TC-015171 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>14</td><td>TC-015199, TC-015200, TC-015201, TC-015202, TC-015204, TC-015205, TC-015206, TC-015207, TC-015208, TC-015209, TC-015210, TC-015211, TC-015212, TC-015213</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>9</td><td>TC-015027 (step 2), TC-015028 (step 2), TC-015069 (step 2), TC-015070 (step 2), TC-015109 (step 2), TC-015110 (step 2), TC-015134 (step 2), TC-015152 (step 2), TC-015170 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>247</td><td>TC-015000, TC-015001, TC-015002, TC-015004, TC-015005, TC-015006, TC-015007, TC-015008, TC-015010, TC-015011, TC-015018, TC-015019, TC-015020, TC-015021, TC-015022, TC-015023, TC-015024, TC-015025, TC-015025 (step 2), TC-015026, TC-015026 (step 2), TC-015027, TC-015028, TC-015029, TC-015030, TC-015030 (step 2), TC-015030 (step 3), TC-015031, TC-015031 (step 2), TC-015031 (step 3), TC-015032, TC-015032 (step 2), TC-015033, TC-015033 (step 2), TC-015033 (step 3), TC-015033 (step 4), TC-015034, TC-015034 (step 2), TC-015035, TC-015035 (step 2), TC-015036, TC-015039, TC-015041, TC-015042, TC-015043, TC-015044, TC-015045, TC-015046, TC-015047, TC-015049, TC-015050, TC-015051, TC-015052, TC-015053, TC-015055, TC-015056, TC-015063, TC-015064, TC-015065, TC-015066, TC-015067, TC-015067 (step 2), TC-015068, TC-015068 (step 2), TC-015069, TC-015070, TC-015071, TC-015072, TC-015072 (step 2), TC-015072 (step 3), TC-015073, TC-015073 (step 2), TC-015073 (step 3), TC-015074, TC-015074 (step 2), TC-015075, TC-015075 (step 2), TC-015075 (step 3), TC-015075 (step 4), TC-015076, TC-015076 (step 2), TC-015077, TC-015077 (step 2), TC-015078, TC-015080, TC-015081, TC-015083, TC-015084, TC-015085, TC-015086, TC-015088, TC-015089, TC-015090, TC-015091, TC-015092, TC-015094, TC-015095, TC-015102, TC-015103, TC-015104, TC-015105, TC-015106, TC-015107, TC-015107 (step 2), TC-015108, TC-015108 (step 2), TC-015109, TC-015110, TC-015111, TC-015112, TC-015112 (step 2), TC-015112 (step 3), TC-015113, TC-015113 (step 2), TC-015113 (step 3), TC-015114, TC-015114 (step 2), TC-015115, TC-015115 (step 2), TC-015115 (step 3), TC-015115 (step 4), TC-015116, TC-015116 (step 2), TC-015117, TC-015117 (step 2), TC-015118, TC-015120, TC-015121, TC-015123, TC-015124, TC-015125, TC-015126, TC-015127, TC-015128, TC-015128 (step 2), TC-015129, TC-015129 (step 2), TC-015130, TC-015130 (step 2), TC-015130 (step 3), TC-015131, TC-015131 (step 2), TC-015131 (step 3), TC-015132, TC-015132 (step 2), TC-015133, TC-015133 (step 2), TC-015134, TC-015135, TC-015136, TC-015136 (step 2), TC-015136 (step 3), TC-015137, TC-015137 (step 2), TC-015138, TC-015138 (step 2), TC-015139, TC-015140, TC-015140 (step 2), TC-015142, TC-015143, TC-015144, TC-015145, TC-015146, TC-015146 (step 2), TC-015147, TC-015147 (step 2), TC-015148, TC-015148 (step 2), TC-015148 (step 3), TC-015149, TC-015149 (step 2), TC-015149 (step 3), TC-015150, TC-015150 (step 2), TC-015151, TC-015151 (step 2), TC-015152, TC-015153, TC-015154, TC-015154 (step 2), TC-015154 (step 3), TC-015155, TC-015155 (step 2), TC-015156, TC-015156 (step 2), TC-015157, TC-015158, TC-015158 (step 2), TC-015159, TC-015160, TC-015161, TC-015162, TC-015163, TC-015164, TC-015164 (step 2), TC-015165, TC-015165 (step 2), TC-015166, TC-015166 (step 2), TC-015166 (step 3), TC-015167, TC-015167 (step 2), TC-015167 (step 3), TC-015168, TC-015168 (step 2), TC-015169, TC-015169 (step 2), TC-015170, TC-015171, TC-015172, TC-015172 (step 2), TC-015172 (step 3), TC-015173, TC-015173 (step 2), TC-015174, TC-015174 (step 2), TC-015175, TC-015176, TC-015176 (step 2), TC-015177, TC-015178, TC-015179, TC-015180, TC-015181, TC-015181 (step 2), TC-015182, TC-015182 (step 2), TC-015183, TC-015185, TC-015186, TC-015187, TC-015188, TC-015188 (step 2), TC-015189, TC-015189 (step 2), TC-015190, TC-015191, TC-015192, TC-015193, TC-015194, TC-015195, TC-015195 (step 2), TC-015196, TC-015196 (step 2), TC-015197, TC-015198</td></tr></tbody></table>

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

**122 test cases · 186 test data files** (109 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 122 · `needs_client_input` 67 · `requires_review` 120<br>**Example:** **TC-015000**<br>**Test case IDs:** TC-015000..TC-015002, TC-015004..TC-015008, TC-015010..TC-015011, TC-015018..TC-015036, TC-015039, TC-015041..TC-015047, TC-015049..TC-015053, TC-015055..TC-015056, TC-015063..TC-015078, TC-015080..TC-015081, TC-015083, TC-015124..TC-015140, TC-015142..TC-015159, TC-015178..TC-015183, TC-015185..TC-015191, TC-015199..TC-015202, TC-015204..TC-015208, TC-015216..TC-015217<br>

<details><summary>All 122 test cases (ID - name)</summary>

• **TC-015000** (BR50_TS1_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015001 (BR50_TS1_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015002 (BR50_TS1_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015004 (BR50_TS1_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015005 (BR50_TS1_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015006 (BR50_TS1_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015007 (BR50_TS1_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015008 (BR50_TS1_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015010 (BR50_TS1_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015011 (BR50_TS1_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015018 (BR50_TS1_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015019 (BR50_TS1_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015020 (BR50_TS1_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015021 (BR50_TS1_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015022 (BR50_TS1_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015023 (BR50_TS1_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015024 (BR50_TS1_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-015025 (BR50_TS1_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015026 (BR50_TS1_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015027 (BR50_TS1_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015028 (BR50_TS1_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015029 (BR50_TS1_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015030 (BR50_TS1_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015031 (BR50_TS1_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015032 (BR50_TS1_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015033 (BR50_TS1_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015034 (BR50_TS1_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015035 (BR50_TS1_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015036 (BR50_TS1_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015039 (BR50_TS1_TC30) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015041 (BR50_TS1_TC31) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015042 (BR50_TS1_TC32) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015043 (BR50_TS1_TC33) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015044 (BR50_TS1_TC34) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015045 (BR50_TS2_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015046 (BR50_TS2_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015047 (BR50_TS2_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015049 (BR50_TS2_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015050 (BR50_TS2_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015051 (BR50_TS2_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015052 (BR50_TS2_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015053 (BR50_TS2_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015055 (BR50_TS2_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015056 (BR50_TS2_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015063 (BR50_TS2_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015064 (BR50_TS2_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015065 (BR50_TS2_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015066 (BR50_TS2_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015067 (BR50_TS2_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015068 (BR50_TS2_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015069 (BR50_TS2_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015070 (BR50_TS2_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015071 (BR50_TS2_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015072 (BR50_TS2_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015073 (BR50_TS2_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015074 (BR50_TS2_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015075 (BR50_TS2_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015076 (BR50_TS2_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015077 (BR50_TS2_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015078 (BR50_TS2_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015080 (BR50_TS2_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015081 (BR50_TS2_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015083 (BR50_TS2_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015124 (BR50_TS4_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015125 (BR50_TS4_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015126 (BR50_TS4_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015127 (BR50_TS4_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015128 (BR50_TS4_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015129 (BR50_TS4_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015130 (BR50_TS4_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015131 (BR50_TS4_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015132 (BR50_TS4_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015133 (BR50_TS4_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015134 (BR50_TS4_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015135 (BR50_TS4_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015136 (BR50_TS4_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015137 (BR50_TS4_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015138 (BR50_TS4_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015139 (BR50_TS4_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015140 (BR50_TS4_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015142 (BR50_TS5_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015143 (BR50_TS5_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015144 (BR50_TS5_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015145 (BR50_TS5_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015146 (BR50_TS5_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015147 (BR50_TS5_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015148 (BR50_TS5_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015149 (BR50_TS5_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015150 (BR50_TS5_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015151 (BR50_TS5_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015152 (BR50_TS5_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-015153 (BR50_TS5_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015154 (BR50_TS5_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015155 (BR50_TS5_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015156 (BR50_TS5_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015157 (BR50_TS5_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015158 (BR50_TS5_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015159 (BR50_TS5_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015178 (BR50_TS7_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-015179 (BR50_TS7_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-015180 (BR50_TS7_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-015181 (BR50_TS7_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-015182 (BR50_TS7_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015183 (BR50_TS7_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015185 (BR50_TS8_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015186 (BR50_TS8_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015187 (BR50_TS8_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015188 (BR50_TS8_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-015189 (BR50_TS8_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015190 (BR50_TS8_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015191 (BR50_TS8_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015199 (BR50_TS10_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-015200 (BR50_TS10_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-015201 (BR50_TS10_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-015202 (BR50_TS10_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015204 (BR50_TS11_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-015205 (BR50_TS11_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-015206 (BR50_TS11_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-015207 (BR50_TS11_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015208 (BR50_TS11_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015216 (BR50_TS4_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-015217 (BR50_TS4_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-015000** (BR50_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015000.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015000.json>))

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
      "AccountNumber": "739944794608544656344698",
      "CardDiscretionaryBlockData": "596856687537018720144586811190150717298724533600508",  // ❌ ACTUAL "596856687537018720144586811190150717298724533600508" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "9387ED5DC2CC2F1D69017E5C2361D760833A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150001",
      "ApprovalNumber": "ERZU2U",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `596856687537018720144586811190150717298724533600508` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-015000.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015000.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 186 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>003007237928710906229625896083018596061931040606045</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015156, TC-015156 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>041339570615665940424511138532727064093555376717676</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015074, TC-015074 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>043591893733749195607232961531577335750876258518814</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015067, TC-015067 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>044833547577803309897627523685779237204044469107198</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-015033, TC-015033 (step 2), TC-015033 (step 3), TC-015033 (step 4)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>056673620216726448809351741136105966449198022951579</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015025, TC-015025 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>058580536248829224763123059230165475871809073526928</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015155, TC-015155 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>081456172065497902357771419284526030532588671575639</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015030, TC-015030 (step 2), TC-015030 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>085714410027859340348591189643281197396040545118443</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015186</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>093223924290553925951021207928455033064867124062734</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015136, TC-015136 (step 2), TC-015136 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>109358122331838727457662989384264539451115077364340</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015078</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>116794097584347749610954013090230010021462852131860</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015188, TC-015188 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>127812077320007638872591767114159859896452874567072</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015035, TC-015035 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>225113298805607665431134407540143707663539733207225</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015027, TC-015027 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>247912715884180286532760495588702141936193954065918</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015201</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>261232914424439052427339177136860887743208627401759</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015199</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>269446791955395364329912711185693832623767053248026</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015068, TC-015068 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>271085504830194625742927066515703980397020609643139</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015032, TC-015032 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>274643864352765911986154622236795728574424480287992</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015071 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>277321583050199037590246616836152495210005737632215</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015217</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>277495961036900666400009610290983004115151589688383</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015026, TC-015026 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>300382823173165106350363580590903169719406955847672</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015076, TC-015076 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>302293205153124372019658750560501864901420643351912</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015152, TC-015152 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>306351333244478625544123039008537399649618752098783</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015206</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>315444410223975318957807620383316984350585454828800</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015158, TC-015158 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>316727819593757500615835334011247515751922114959859</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015133, TC-015133 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>325765066234163933380023382583030010812958938762808</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015146, TC-015146 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>343853163596666356833868043205589948116632485096061</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015182, TC-015182 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>346570731576533053722608062827605413286553871740827</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015002</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>356877724050314744904346581978355943514614597603999</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015034, TC-015034 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>360542208609004351594942594641519829836479468587573</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015150, TC-015150 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>390327830489013727135233793440261846019615260760695</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015189, TC-015189 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>402616163398564055347030104716203773281489364661955</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015131, TC-015131 (step 2), TC-015131 (step 3)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>412316183091092550266437105201551551997473034303811</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-015075, TC-015075 (step 2), TC-015075 (step 3), TC-015075 (step 4)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>437511432936718766680908807449685089394094571889233</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015140, TC-015140 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>454365791100733552338625234039722148219082024950818</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015072, TC-015072 (step 2), TC-015072 (step 3)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>455617518009502551308303250424509657129487091266582</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015036</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>462591054069399319141815968517947265495402681767760</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015132, TC-015132 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>463175471145588228603563495784761011296824732822463</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015178</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>470237535579609220710783303520871395269098380287672</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015144</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>476325297780435636078109479955014758305470166316910</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015137, TC-015137 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>549969793532856306975347834229628366579890965940408</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015202</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>555092725292038077919975163369186788218556483498260</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015205</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>566315690756504918759036041689424472234020192154503</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015135 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>577143270401233042863414302784100410697881465577146</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015031, TC-015031 (step 2), TC-015031 (step 3)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>581739490210179480090908372476132921709333579161419</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015128, TC-015128 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>582525715726439011292074815082882666520473443493288</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015143</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>593900904259125945366491499733203137270226632061311</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015153 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596291570117642175729468940827535422981558470222601</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015154, TC-015154 (step 2), TC-015154 (step 3)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596856687537018720144586811190150717298724533600508</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>17</td><td>TC-015000, TC-015004, TC-015005, TC-015006, TC-015007, TC-015008, TC-015010, TC-015011, TC-015018, TC-015019, TC-015020, TC-015021, TC-015022, TC-015023, TC-015024, TC-015039, TC-015041</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596959610730158248259644809834910732608863673118700</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015190</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>603176007315715530749132104285075993074207163389690</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-015045, TC-015049, TC-015050, TC-015051, TC-015052, TC-015053, TC-015055, TC-015056, TC-015063, TC-015064, TC-015065, TC-015066, TC-015080, TC-015081, TC-015083</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>608248886854769434656459767072329947267108551463341</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015149, TC-015149 (step 2), TC-015149 (step 3)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>618150512793933914735645081744448770231537666124435</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015216</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>646480336656872688144748681701449761104432128030367</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015070, TC-015070 (step 2)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>673655352226749842793940017486523203330712600994409</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015183</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>698695250070793046460211217110799246905676091931700</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015134, TC-015134 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>700668072416973724406306111053549792643908759360637</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015047</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>708207460656377652044090517764914565342785935368186</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015204, TC-015208</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>713053534793539163120047139563627992474403454122588</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015029</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>715066574306010912500140435385377913841949109849422</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015180</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>715758066399751151951453821296729345178792738577677</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015028, TC-015028 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>739863437320101665475130105832288489945148557133028</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015135</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>743946395720008183768996024171244726763838636633218</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015147, TC-015147 (step 2)</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>754294318235990113849791112198622176464736535662920</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015044</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>756855930378795242319638840436607069145192626759429</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015029 (step 2)</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>759399305671165829760402434018596466430312585144406</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015142, TC-015145, TC-015159</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>761929248101755706731536592736428425598042173180186</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015200</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>772472944908690905520872577987057393747924026141293</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015125</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>782205792260041538633482989194078956098370811278456</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015001</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>790526780776593663900169883362035214125273591484574</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015129, TC-015129 (step 2)</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>804969890517288032375883081117054304275403290411706</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015207</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807405189177287344717429165313818446037127164932410</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015157</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>813382407620066984402021732629426818603600111263576</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015181, TC-015181 (step 2)</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>813816579166937151817051347206943803110487888295075</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015043</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>814659150583909501220074980389264205245605678701238</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015179</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>817131553775075860470385159082961795027639846132938</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015073, TC-015073 (step 2), TC-015073 (step 3)</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>818108782720536671210131442822615274915653708401264</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015077, TC-015077 (step 2)</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>849197336894087825385194481573639210338774311695169</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015138, TC-015138 (step 2)</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>856349119524573985624573523086653848597952577471472</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015185, TC-015191</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>867865550888500145070951273171952823169223239245822</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015046</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>870419828295674487891576073972062057372807449032637</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015151, TC-015151 (step 2)</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>883850679899494852809155502694731224110094068445873</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015069, TC-015069 (step 2)</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>885272687588974090493620839907370925662846883024911</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015042</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>892817298739334351077554707359407601343677800920185</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015124, TC-015127</td></tr><tr><td>85</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>896585888954903762078548537399039930571793054619935</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015139</td></tr><tr><td>86</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>912050575552200766370487390804261691806765318928291</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015153</td></tr><tr><td>87</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>914063612201420189449005064411239358986966282830282</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015187</td></tr><tr><td>88</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>926851469974159750328272184602711034329214175160684</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015126</td></tr><tr><td>89</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>941090758449291612087289788958337670663853112362672</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015071</td></tr><tr><td>90</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>946002191804167214210253445782920469161103594496526</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015130, TC-015130 (step 2), TC-015130 (step 3)</td></tr><tr><td>91</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>948774677281359443148297199886564268032933690398634</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015148, TC-015148 (step 2), TC-015148 (step 3)</td></tr></tbody></table>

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

**91 test cases · 94 test data files** (85 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 91 · `needs_client_input` 60 · `requires_review` 91<br>**Example:** **TC-015000**<br>**Test case IDs:** TC-015000..TC-015002, TC-015004..TC-015008, TC-015010..TC-015011, TC-015018..TC-015036, TC-015039, TC-015041..TC-015042, TC-015045..TC-015047, TC-015049..TC-015053, TC-015055..TC-015056, TC-015063..TC-015078, TC-015080..TC-015081, TC-015083..TC-015086, TC-015088..TC-015092, TC-015094..TC-015095, TC-015102..TC-015118, TC-015120..TC-015121, TC-015123<br>

<details><summary>All 91 test cases (ID - name)</summary>

• **TC-015000** (BR50_TS1_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015001 (BR50_TS1_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015002 (BR50_TS1_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015004 (BR50_TS1_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015005 (BR50_TS1_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015006 (BR50_TS1_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015007 (BR50_TS1_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015008 (BR50_TS1_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015010 (BR50_TS1_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015011 (BR50_TS1_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015018 (BR50_TS1_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015019 (BR50_TS1_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015020 (BR50_TS1_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015021 (BR50_TS1_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015022 (BR50_TS1_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015023 (BR50_TS1_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015024 (BR50_TS1_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-015025 (BR50_TS1_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015026 (BR50_TS1_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015027 (BR50_TS1_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015028 (BR50_TS1_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015029 (BR50_TS1_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015030 (BR50_TS1_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015031 (BR50_TS1_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015032 (BR50_TS1_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015033 (BR50_TS1_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015034 (BR50_TS1_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015035 (BR50_TS1_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015036 (BR50_TS1_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015039 (BR50_TS1_TC30) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015041 (BR50_TS1_TC31) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015042 (BR50_TS1_TC32) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015045 (BR50_TS2_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015046 (BR50_TS2_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015047 (BR50_TS2_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015049 (BR50_TS2_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015050 (BR50_TS2_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015051 (BR50_TS2_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015052 (BR50_TS2_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015053 (BR50_TS2_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015055 (BR50_TS2_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015056 (BR50_TS2_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015063 (BR50_TS2_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015064 (BR50_TS2_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015065 (BR50_TS2_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015066 (BR50_TS2_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015067 (BR50_TS2_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015068 (BR50_TS2_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015069 (BR50_TS2_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015070 (BR50_TS2_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015071 (BR50_TS2_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015072 (BR50_TS2_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015073 (BR50_TS2_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015074 (BR50_TS2_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015075 (BR50_TS2_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015076 (BR50_TS2_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015077 (BR50_TS2_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015078 (BR50_TS2_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015080 (BR50_TS2_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015081 (BR50_TS2_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015083 (BR50_TS2_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015084 (BR50_TS3_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015085 (BR50_TS3_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015086 (BR50_TS3_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015088 (BR50_TS3_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015089 (BR50_TS3_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015090 (BR50_TS3_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015091 (BR50_TS3_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015092 (BR50_TS3_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015094 (BR50_TS3_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015095 (BR50_TS3_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015102 (BR50_TS3_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015103 (BR50_TS3_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015104 (BR50_TS3_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015105 (BR50_TS3_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015106 (BR50_TS3_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015107 (BR50_TS3_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015108 (BR50_TS3_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015109 (BR50_TS3_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015110 (BR50_TS3_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015111 (BR50_TS3_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015112 (BR50_TS3_TC21) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015113 (BR50_TS3_TC22) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015114 (BR50_TS3_TC23) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015115 (BR50_TS3_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015116 (BR50_TS3_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015117 (BR50_TS3_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015118 (BR50_TS3_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015120 (BR50_TS3_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015121 (BR50_TS3_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015123 (BR50_TS3_TC30) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-015000** (BR50_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015000.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015000.json>))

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
      "AccountNumber": "739944794608544656344698",
      "CardDiscretionaryBlockData": "596856687537018720144586811190150717298724533600508",
      "EncryptedPINBlockData": "9387ED5DC2CC2F1D69017E5C2361D760833A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150001",
      "ApprovalNumber": "ERZU2U",  // ❌ ACTUAL "ERZU2U" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `ERZU2U` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-015000.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015000.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 94 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0MXPTV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015072</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>143K7M</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-015045, TC-015046, TC-015047, TC-015049, TC-015050, TC-015051, TC-015052, TC-015053, TC-015055, TC-015056, TC-015063, TC-015064, TC-015065, TC-015066, TC-015080, TC-015081, TC-015083</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1IG5IJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015115</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1TR5HC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015108</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>36QOQ7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015074</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6WKMLN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015112</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9Z1T0L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015071</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A21TWX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015113 (step 3)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A5V21J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015032</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A8F8P3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015033</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AI9O0G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015068</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BSEMTE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015070</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C9OWXC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015034</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ERZU2U</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-015000, TC-015001, TC-015002, TC-015004, TC-015005, TC-015006, TC-015007, TC-015008, TC-015010, TC-015011, TC-015018, TC-015019, TC-015020, TC-015021, TC-015022, TC-015023, TC-015024, TC-015039, TC-015041, TC-015042</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FD0XN3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015077</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GFZXYN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015031</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I1QFWR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015117</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IRBPEO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015110</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J48B2P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015114</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JBLQKK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015073 (step 3)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JCQ6DL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015026</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JFDN8A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015111</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JV152F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015028</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KROVMI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015073</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LJYJAL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015029</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LWPEB5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015076</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M3PYV9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015031 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MIB3CL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015035</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O737DB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015030</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OFSTW4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015036</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R50I2W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015078</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S1J8FC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015069</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SO9ZWW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015113</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T3YX2L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015118</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T9L5EQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015116</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TTAC00</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015109</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UQQ5FO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015107</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VCD8SI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015025</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VVAI5F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015075</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YG2S36</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-015084, TC-015085, TC-015086, TC-015088, TC-015089, TC-015090, TC-015091, TC-015092, TC-015094, TC-015095, TC-015102, TC-015103, TC-015104, TC-015105, TC-015106, TC-015120, TC-015121, TC-015123</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZQ6AVD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015067</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZR3M6P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015027</td></tr></tbody></table>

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

**27 test cases · 27 test data files** (27 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 17 · `requires_review` 27<br>**Example:** **TC-015034**<br>**Test case IDs:** TC-015034..TC-015036, TC-015076..TC-015078, TC-015116..TC-015118, TC-015137..TC-015139, TC-015155..TC-015157, TC-015173..TC-015175, TC-015182..TC-015183, TC-015189..TC-015190, TC-015196..TC-015197, TC-015202, TC-015207, TC-015212<br>

<details><summary>All 27 test cases (ID - name)</summary>

• **TC-015034** (BR50_TS1_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015035 (BR50_TS1_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015036 (BR50_TS1_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015076 (BR50_TS2_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015077 (BR50_TS2_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015078 (BR50_TS2_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015116 (BR50_TS3_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015117 (BR50_TS3_TC26) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015118 (BR50_TS3_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015137 (BR50_TS4_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015138 (BR50_TS4_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015139 (BR50_TS4_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015155 (BR50_TS5_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015156 (BR50_TS5_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015157 (BR50_TS5_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015173 (BR50_TS6_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015174 (BR50_TS6_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015175 (BR50_TS6_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015182 (BR50_TS7_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015183 (BR50_TS7_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015189 (BR50_TS8_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015190 (BR50_TS8_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015196 (BR50_TS9_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015197 (BR50_TS9_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015202 (BR50_TS10_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015207 (BR50_TS11_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015212 (BR50_TS12_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-015034** (BR50_TS1_TC27) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015034.step1.purchase.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015034.step1.purchase.json>))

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
      "AccountNumber": "943133036475602766187887",
      "CardDiscretionaryBlockData": "356877724050314744904346581978355943514614597603999",
      "EncryptedPINBlockData": "8A4EDA648DBD404F13F3742CC056E522B75B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150341",
      "ApprovalNumber": "C9OWXC",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-015034.step2.reversal.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015034.step2.reversal.json>))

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
      "AccountNumber": "943133036475602766187887",
      "CardDiscretionaryBlockData": "356877724050314744904346581978355943514614597603999",
      "EncryptedPINBlockData": "059FD0A61E4183AD82504E29A39E3CAA6A4F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150341",
      "ApprovalNumber": "LSW3YU",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-015034.step3.totals.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015034.step3.totals.json>))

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
      "HardwareVersion": "072KOCAE",
      "SoftwareVersion": "KGVC48HI",
      "FirmwareVersion": "NBBYJMOO",
      "SequenceNumber": "150342",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-015034.step3.totals.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015034.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 27 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>27</td><td>TC-015034 (step 3), TC-015035 (step 3), TC-015036 (step 2), TC-015076 (step 3), TC-015077 (step 3), TC-015078 (step 2), TC-015116 (step 3), TC-015117 (step 3), TC-015118 (step 2), TC-015137 (step 3), TC-015138 (step 3), TC-015139 (step 2), TC-015155 (step 3), TC-015156 (step 3), TC-015157 (step 2), TC-015173 (step 3), TC-015174 (step 3), TC-015175 (step 2), TC-015182 (step 3), TC-015183 (step 2), TC-015189 (step 3), TC-015190 (step 2), TC-015196 (step 3), TC-015197 (step 2), TC-015202 (step 2), TC-015207 (step 2), TC-015212 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-015041**<br>**Test case IDs:** TC-015041, TC-015083, TC-015123<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015041** (BR50_TS1_TC31) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015083 (BR50_TS2_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015123 (BR50_TS3_TC30) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-015041** (BR50_TS1_TC31) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015041.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015041.json>))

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
      "AccountNumber": "739944794608544656344698",
      "CardDiscretionaryBlockData": "596856687537018720144586811190150717298724533600508",
      "EncryptedPINBlockData": "9387ED5DC2CC2F1D69017E5C2361D760833A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150411",
      "ApprovalNumber": "ERZU2U",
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
          "VariableInformation": "5535"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-015041.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015041.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>3</td><td>TC-015041, TC-015083, TC-015123</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-015105**<br>**Test case IDs:** TC-015105<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-015105** (BR50_TS3_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-015105** (BR50_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015105.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015105.json>))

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
      "AccountNumber": "781293965007803377790723",
      "CardDiscretionaryBlockData": "849081133152451004679749682901695500980279692372748",
      "EncryptedPINBlockData": "6508F664C8FF4FEBF110158E288F3233E070",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151051",
      "ApprovalNumber": "YG2S36",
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
      "TokenPANSuffix": "0431",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-015105.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015105.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-015105</td></tr></tbody></table>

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-015042**<br>**Test case IDs:** TC-015042..TC-015044<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015042** (BR50_TS1_TC32) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015043 (BR50_TS1_TC33) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015044 (BR50_TS1_TC34) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-007` · High

</td>
<td align="left" valign="top">

**Test cases for debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Debit test cases use Mail/Phone Purchase (6), Mail/Phone Authorization Only (B) and Account Verification (A), which 10.2.2 (p.97) does not list for debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following point-of-sale transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following customer-activated transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-015042** (BR50_TS1_TC32) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-015042.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015042.json>))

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
      "AccountNumber": "802781193262762482598923",
      "CardDiscretionaryBlockData": "885272687588974090493620839907370925662846883024911",
      "EncryptedPINBlockData": "326E68FA21AB03F809F775EC7A9B9EF62A91",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150421",
      "ApprovalNumber": "ERZU2U",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-015042</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-015044</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-015043</td></tr></tbody></table>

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-015131**<br>**Test case IDs:** TC-015131, TC-015149, TC-015167<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015131** (BR50_TS4_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015149 (BR50_TS5_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015167 (BR50_TS6_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-008` · High

</td>
<td align="left" valign="top">

**Debit test cases do not send a Time-out Reversal for a debit Completion.**<br><br>**Why this is a defect:** 2026-5 notes that a Time-out Reversal for a debit Completion transaction is not supported.<br><br>**Effect:** The flow tests a transaction the platform does not support; its outcome cannot be verified.<br><br>**Fix:** Remove the time-out reversal leg after the completion (or redesign as a negative test).<br><br>**Review:** ❌ confirmed - Debit flows send a Time-out Reversal of a Completion, which p.97 states is not supported.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-015131** (BR50_TS4_TC10) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 timeout_reversal (Transaction Type Z, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/2):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015131.step1.auth-only.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015131.step1.auth-only.json>))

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
      "AccountNumber": "582271128698776737055497",
      "CardDiscretionaryBlockData": "402616163398564055347030104716203773281489364661955",
      "EncryptedPINBlockData": "A5C50D3628EEBD3BCFA7EC0CC028134539A1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151311",
      "ApprovalNumber": "BF6TDY",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-015131.step2.completion.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015131.step2.completion.json>))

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
      "AccountNumber": "582271128698776737055497",
      "CardDiscretionaryBlockData": "402616163398564055347030104716203773281489364661955",
      "EncryptedPINBlockData": "BA169AD0B2C07714B9D1D98AFE6980BF7B06",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151311",
      "ApprovalNumber": "HLL7DT",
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

<br>**Step 3 - timeout_reversal - Financial Transaction Request** ([TD-TC-015131.step3.timeout-reversal.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015131.step3.timeout-reversal.json>))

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
      "AccountNumber": "582271128698776737055497",
      "CardDiscretionaryBlockData": "402616163398564055347030104716203773281489364661955",
      "EncryptedPINBlockData": "DFDB6A95CDEFD877E68CF1D28B29CAD771B7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151311",
      "ApprovalNumber": "PSSJ62",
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

**What is wrong:** `/tx_legs/2/code`<br>• **Actual** = `Z` ❌<br>• **Expected** = no Time-out Reversal of a debit Completion ✅<br>• **Note**: step 3 time-out reverses the completion at step 2<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_cases/test_cases.jsonl>) → `/tx_legs/2/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/2/code</code></td><td><code>Z</code></td><td>no Time-out Reversal of a debit Completion</td><td>3</td><td>TC-015131, TC-015149, TC-015167</td></tr></tbody></table>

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

**99 test cases · 111 test data files** (87 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 99 · `needs_client_input` 72 · `requires_review` 99<br>**Example:** **TC-015124**<br>**Test case IDs:** TC-015025, TC-015027, TC-015034, TC-015042..TC-015044, TC-015067, TC-015069, TC-015076, TC-015107, TC-015109, TC-015116, TC-015124..TC-015140, TC-015142..TC-015183, TC-015185..TC-015202, TC-015204..TC-015213<br>

<details><summary>All 99 test cases (ID - name)</summary>

• TC-015025 (BR50_TS1_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015027 (BR50_TS1_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015034 (BR50_TS1_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015042 (BR50_TS1_TC32) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015043 (BR50_TS1_TC33) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015044 (BR50_TS1_TC34) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-015067 (BR50_TS2_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015069 (BR50_TS2_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015076 (BR50_TS2_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015107 (BR50_TS3_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015109 (BR50_TS3_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015116 (BR50_TS3_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-015124** (BR50_TS4_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015125 (BR50_TS4_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015126 (BR50_TS4_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015127 (BR50_TS4_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015128 (BR50_TS4_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015129 (BR50_TS4_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015130 (BR50_TS4_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015131 (BR50_TS4_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015132 (BR50_TS4_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015133 (BR50_TS4_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015134 (BR50_TS4_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015135 (BR50_TS4_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015136 (BR50_TS4_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015137 (BR50_TS4_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015138 (BR50_TS4_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015139 (BR50_TS4_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015140 (BR50_TS4_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015142 (BR50_TS5_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015143 (BR50_TS5_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015144 (BR50_TS5_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015145 (BR50_TS5_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015146 (BR50_TS5_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015147 (BR50_TS5_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015148 (BR50_TS5_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015149 (BR50_TS5_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015150 (BR50_TS5_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015151 (BR50_TS5_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015152 (BR50_TS5_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-015153 (BR50_TS5_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015154 (BR50_TS5_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015155 (BR50_TS5_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015156 (BR50_TS5_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015157 (BR50_TS5_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015158 (BR50_TS5_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015159 (BR50_TS5_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015160 (BR50_TS6_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-015161 (BR50_TS6_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015162 (BR50_TS6_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015163 (BR50_TS6_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-015164 (BR50_TS6_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-015165 (BR50_TS6_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015166 (BR50_TS6_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015167 (BR50_TS6_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015168 (BR50_TS6_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015169 (BR50_TS6_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015170 (BR50_TS6_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-015171 (BR50_TS6_TC13) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015172 (BR50_TS6_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015173 (BR50_TS6_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015174 (BR50_TS6_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015175 (BR50_TS6_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015176 (BR50_TS6_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015177 (BR50_TS6_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015178 (BR50_TS7_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-015179 (BR50_TS7_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-015180 (BR50_TS7_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-015181 (BR50_TS7_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-015182 (BR50_TS7_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015183 (BR50_TS7_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015185 (BR50_TS8_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015186 (BR50_TS8_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015187 (BR50_TS8_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015188 (BR50_TS8_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-015189 (BR50_TS8_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015190 (BR50_TS8_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015191 (BR50_TS8_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015192 (BR50_TS9_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-015193 (BR50_TS9_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015194 (BR50_TS9_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015195 (BR50_TS9_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-015196 (BR50_TS9_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015197 (BR50_TS9_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015198 (BR50_TS9_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015199 (BR50_TS10_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-015200 (BR50_TS10_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-015201 (BR50_TS10_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-015202 (BR50_TS10_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-015204 (BR50_TS11_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-015205 (BR50_TS11_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-015206 (BR50_TS11_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-015207 (BR50_TS11_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015208 (BR50_TS11_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-015209 (BR50_TS12_TC1) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-015210 (BR50_TS12_TC2) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-015211 (BR50_TS12_TC3) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-015212 (BR50_TS12_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015213 (BR50_TS12_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-015124** (BR50_TS4_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015124.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015124.json>))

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
      "AccountNumber": "561564912424319651916606",
      "CardDiscretionaryBlockData": "892817298739334351077554707359407601343677800920185",
      "EncryptedPINBlockData": "546BCC52445C5D15EBFEA0F6240974941E52",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151241",
      "ApprovalNumber": "2IMFHU",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-015124.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015124.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 111 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>111</td><td>TC-015025 (step 2), TC-015027 (step 2), TC-015034 (step 2), TC-015042, TC-015043, TC-015044, TC-015067 (step 2), TC-015069 (step 2), TC-015076 (step 2), TC-015107 (step 2), TC-015109 (step 2), TC-015116 (step 2), TC-015124, TC-015125, TC-015126, TC-015127, TC-015128, TC-015129, TC-015130, TC-015130 (step 3), TC-015131, TC-015132, TC-015133, TC-015134, TC-015135, TC-015135 (step 2), TC-015136, TC-015137, TC-015138, TC-015139, TC-015140, TC-015142, TC-015143, TC-015144, TC-015145, TC-015146, TC-015147, TC-015148, TC-015148 (step 3), TC-015149, TC-015150, TC-015151, TC-015152, TC-015153, TC-015153 (step 2), TC-015154, TC-015155, TC-015156, TC-015157, TC-015158, TC-015159, TC-015160, TC-015161, TC-015162, TC-015163, TC-015164, TC-015165, TC-015166, TC-015166 (step 3), TC-015167, TC-015168, TC-015169, TC-015170, TC-015171, TC-015171 (step 2), TC-015172, TC-015173, TC-015174, TC-015175, TC-015176, TC-015177, TC-015178, TC-015179, TC-015180, TC-015181, TC-015181 (step 2), TC-015182, TC-015182 (step 2), TC-015183, TC-015185, TC-015186, TC-015187, TC-015188, TC-015188 (step 2), TC-015189, TC-015189 (step 2), TC-015190, TC-015191, TC-015192, TC-015193, TC-015194, TC-015195, TC-015195 (step 2), TC-015196, TC-015196 (step 2), TC-015197, TC-015198, TC-015199, TC-015200, TC-015201, TC-015202, TC-015204, TC-015205, TC-015206, TC-015207, TC-015208, TC-015209, TC-015210, TC-015211, TC-015212, TC-015213</td></tr></tbody></table>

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

**30 test cases · 33 test data files** (27 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 30 · `needs_client_input` 16 · `requires_review` 30<br>**Example:** **TC-015129**<br>**Test case IDs:** TC-015025, TC-015027, TC-015034, TC-015067, TC-015069, TC-015076, TC-015107, TC-015109, TC-015116, TC-015129..TC-015133, TC-015138, TC-015140, TC-015147..TC-015151, TC-015156, TC-015158, TC-015165..TC-015169, TC-015174, TC-015176<br>

<details><summary>All 30 test cases (ID - name)</summary>

• TC-015025 (BR50_TS1_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015027 (BR50_TS1_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015034 (BR50_TS1_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015067 (BR50_TS2_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015069 (BR50_TS2_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015076 (BR50_TS2_TC24) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015107 (BR50_TS3_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015109 (BR50_TS3_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015116 (BR50_TS3_TC25) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-015129** (BR50_TS4_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015130 (BR50_TS4_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015131 (BR50_TS4_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015132 (BR50_TS4_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015133 (BR50_TS4_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015138 (BR50_TS4_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015140 (BR50_TS4_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015147 (BR50_TS5_TC6) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015148 (BR50_TS5_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015149 (BR50_TS5_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015150 (BR50_TS5_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015151 (BR50_TS5_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015156 (BR50_TS5_TC15) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015158 (BR50_TS5_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-015165 (BR50_TS6_TC7) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-015166 (BR50_TS6_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015167 (BR50_TS6_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-015168 (BR50_TS6_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-015169 (BR50_TS6_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-015174 (BR50_TS6_TC16) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015176 (BR50_TS6_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-019` · Medium

</td>
<td align="left" valign="top">

**A debit void or completion carries only the Account Number and the 4-digit expiration date, not the full track data.**<br><br>**Why this is a defect:** 2026-5 Appendix J states that previously authorized credit and debit transactions (voids and completions) can only pass the account number and expiration date.<br><br>**Effect:** Full track data is stored and resent against debit authorizer regulatory requirements.<br><br>**Fix:** Send only the 4-digit expiration date (YYMM) in Card Discretionary Block Data on debit voids and completions.<br><br>**Review:** ❌ confirmed - Debit voids/reversals and completions send 51 characters of card discretionary data although Appendix J (p.638) allows only the account number and expiration date.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-015129** (BR50_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015129.step1.auth-only.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015129.step1.auth-only.json>))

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
      "AccountNumber": "147036542599622297979200",
      "CardDiscretionaryBlockData": "790526780776593663900169883362035214125273591484574",
      "EncryptedPINBlockData": "10D87D5548D25533D39721B2A64F19B02CD3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151291",
      "ApprovalNumber": "GUAOQJ",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-015129.step2.completion.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015129.step2.completion.json>))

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
      "AccountNumber": "147036542599622297979200",
      "CardDiscretionaryBlockData": "790526780776593663900169883362035214125273591484574",  // ❌ ACTUAL "790526780776593663900169883362035214125273591484574" → ✅ EXPECTED: 7905  [D-LIF-019]
      "EncryptedPINBlockData": "0123179A9DC33E472C03B9251A2716B491DC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151291",
      "ApprovalNumber": "901HLE",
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

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `790526780776593663900169883362035214125273591484574` ❌<br>• **Expected** = the 4-digit expiration date only (YYMM) ✅<br>• **Corrected value** = `7905`<br>• **Note**: completion at step 2: 51 characters of card discretionary data<br><br>**Check by hand:** [TD-TC-015129.step2.completion.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015129.step2.completion.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 33 occurrences of D-LIF-019 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>003007237928710906229625896083018596061931040606045</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015156 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>043591893733749195607232961531577335750876258518814</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015067 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>053207093619267195944788296824013228075686859235871</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015165 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>056673620216726448809351741136105966449198022951579</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015025 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>095584118149543274009778341328938242632732731416149</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015167 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>225113298805607665431134407540143707663539733207225</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015027 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>300382823173165106350363580590903169719406955847672</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015076 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>315444410223975318957807620383316984350585454828800</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015158 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>316727819593757500615835334011247515751922114959859</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015133 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>354058661830146080950926352365320473175880821628660</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015107 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>356877724050314744904346581978355943514614597603999</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015034 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>360542208609004351594942594641519829836479468587573</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015150 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>402616163398564055347030104716203773281489364661955</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015131 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>419527929764225873903853679453572877094407615884246</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015174 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>437511432936718766680908807449685089394094571889233</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015140 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>462591054069399319141815968517947265495402681767760</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015132 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>514170861138557729528548191357809916815382325905678</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015168 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>569692679471880871282322583021599787228247755133546</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015169 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>608248886854769434656459767072329947267108551463341</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015149 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>638909860293530230096518562099732490193324582918425</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015109 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>740063134014406360394605863468625447650386654530872</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-015166 (step 2), TC-015166 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>743946395720008183768996024171244726763838636633218</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015147 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>745277504991494448824886451589802902734569462342865</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015176 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>790526780776593663900169883362035214125273591484574</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015129 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>849197336894087825385194481573639210338774311695169</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015138 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>870419828295674487891576073972062057372807449032637</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015151 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>883850679899494852809155502694731224110094068445873</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015069 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>928232207967800224292298159645243029463361758892303</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015116 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>946002191804167214210253445782920469161103594496526</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-015130 (step 2), TC-015130 (step 3)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>948774677281359443148297199886564268032933690398634</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-015148 (step 2), TC-015148 (step 3)</td></tr></tbody></table>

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-015129**<br>**Test case IDs:** TC-015025, TC-015027, TC-015034, TC-015129..TC-015133, TC-015138, TC-015140<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-015025 (BR50_TS1_TC18) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015027 (BR50_TS1_TC20) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015034 (BR50_TS1_TC27) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-015129** (BR50_TS4_TC8) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015130 (BR50_TS4_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015131 (BR50_TS4_TC10) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015132 (BR50_TS4_TC11) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-015133 (BR50_TS4_TC12) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-015138 (BR50_TS4_TC17) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015140 (BR50_TS4_TC19) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-015129** (BR50_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015129.step1.auth-only.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015129.step1.auth-only.json>))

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
      "AccountNumber": "147036542599622297979200",
      "CardDiscretionaryBlockData": "790526780776593663900169883362035214125273591484574",
      "EncryptedPINBlockData": "10D87D5548D25533D39721B2A64F19B02CD3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151291",
      "ApprovalNumber": "GUAOQJ",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-015129.step2.completion.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015129.step2.completion.json>))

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
      "AccountNumber": "147036542599622297979200",
      "CardDiscretionaryBlockData": "790526780776593663900169883362035214125273591484574",
      "EncryptedPINBlockData": "0123179A9DC33E472C03B9251A2716B491DC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151291",
      "ApprovalNumber": "901HLE",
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-015129.step2.completion.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015129.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-015025 (step 2), TC-015027 (step 2), TC-015034 (step 2), TC-015129 (step 2), TC-015130 (step 2), TC-015130 (step 3), TC-015131 (step 2), TC-015132 (step 2), TC-015133 (step 2), TC-015138 (step 2), TC-015140 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-015010**<br>**Test case IDs:** TC-015010, TC-015055, TC-015094<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015010** (BR50_TS1_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015055 (BR50_TS2_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015094 (BR50_TS3_TC9) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-015010** (BR50_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015010.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015010.json>))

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
      "AccountNumber": "739944794608544656344698",
      "CardDiscretionaryBlockData": "596856687537018720144586811190150717298724533600508",
      "EncryptedPINBlockData": "9387ED5DC2CC2F1D69017E5C2361D760833A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150101",
      "ApprovalNumber": "ERZU2U",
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
          "VariableInformation": "26697468"  // ❌ ACTUAL "26697468" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `26697468` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '26697468' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-015010.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015010.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>26697468</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015010</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>62552203</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015055</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>91836211</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015094</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-015039**<br>**Test case IDs:** TC-015039, TC-015081, TC-015121<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015039** (BR50_TS1_TC30) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015081 (BR50_TS2_TC28) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015121 (BR50_TS3_TC29) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-015039** (BR50_TS1_TC30) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015039.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015039.json>))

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
      "AccountNumber": "739944794608544656344698",
      "CardDiscretionaryBlockData": "596856687537018720144586811190150717298724533600508",
      "EncryptedPINBlockData": "9387ED5DC2CC2F1D69017E5C2361D760833A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150391",
      "ApprovalNumber": "ERZU2U",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-015039.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015039.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>3</td><td>TC-015039, TC-015081, TC-015121</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 1 · `requires_review` 3<br>**Example:** **TC-015005**<br>**Test case IDs:** TC-015005, TC-015050, TC-015089<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015005** (BR50_TS1_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015050 (BR50_TS2_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015089 (BR50_TS3_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-015005** (BR50_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015005.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015005.json>))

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
      "AccountNumber": "739944794608544656344698",
      "CardDiscretionaryBlockData": "596856687537018720144586811190150717298724533600508",
      "EncryptedPINBlockData": "9387ED5DC2CC2F1D69017E5C2361D760833A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "150051",
      "ApprovalNumber": "ERZU2U",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-015005.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015005.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>3</td><td>TC-015005, TC-015050, TC-015089</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-015105**<br>**Test case IDs:** TC-015105<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-015105** (BR50_TS3_TC14) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-015105** (BR50_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015105.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015105.json>))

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
      "AccountNumber": "781293965007803377790723",
      "CardDiscretionaryBlockData": "849081133152451004679749682901695500980279692372748",
      "EncryptedPINBlockData": "6508F664C8FF4FEBF110158E288F3233E070",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151051",
      "ApprovalNumber": "YG2S36",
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
      "TokenPANSuffix": "0431",  // ❌ ACTUAL "0431" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `0431` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-015105.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015105.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>0431</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-015105</td></tr></tbody></table>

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 4 · `requires_review` 6<br>**Example:** **TC-015181**<br>**Test case IDs:** TC-015181..TC-015182, TC-015188..TC-015189, TC-015195..TC-015196<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-015181** (BR50_TS7_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-015182 (BR50_TS7_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-015188 (BR50_TS8_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-015189 (BR50_TS8_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015195 (BR50_TS9_TC4) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-015196 (BR50_TS9_TC5) - BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-015181** (BR50_TS7_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wells Fargo Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-015181.step1.return.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015181.step1.return.json>))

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
      "AccountNumber": "556039652775541620974209",
      "CardDiscretionaryBlockData": "813382407620066984402021732629426818603600111263576",
      "EncryptedPINBlockData": "0BD3F401C61D1CC4D1467FBEAA67249D6415",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151811",
      "ApprovalNumber": "O6FGOI",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-015181.step2.void-return.json](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_data/TD-TC-015181.step2.void-return.json>))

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
      "AccountNumber": "556039652775541620974209",
      "CardDiscretionaryBlockData": "813382407620066984402021732629426818603600111263576",
      "EncryptedPINBlockData": "70C32A7E379B94F3745053E2146194625C4C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "151811",
      "ApprovalNumber": "397XOL",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wells_fargo_direct_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>6</td><td>TC-015181 (step 2), TC-015182 (step 2), TC-015188 (step 2), TC-015189 (step 2), TC-015195 (step 2), TC-015196 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011742Z` · 2026-12-13 01:17 UTC
