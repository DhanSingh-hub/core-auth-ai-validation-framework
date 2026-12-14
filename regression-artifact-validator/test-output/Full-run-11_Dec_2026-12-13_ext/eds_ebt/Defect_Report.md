# Full-run-11_Dec - eds_ebt (BR86 BUYPASS ATL105 EDS EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/eds_ebt](<../../../Full-run-11_Dec/eds_ebt>) - BR `eds_ebt` (BR86 BUYPASS ATL105 EDS EBT, build `full-atl105-573dd59ab0`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-023015**<br>**Test case IDs:** TC-023015..TC-023016, TC-023018..TC-023020, TC-023022..TC-023023, TC-023027..TC-023031, TC-023033..TC-023045, TC-023048, TC-023050..TC-023057, TC-023059..TC-023061, TC-023063..TC-023064, TC-023068..TC-023071, TC-023073..TC-023083, TC-023085..TC-023086, TC-023088..TC-023090, TC-023092..TC-023094, TC-023096..TC-023097, TC-023101..TC-023104, TC-023106..TC-023117, TC-023119..TC-023120, TC-023122..TC-023124, TC-023126..TC-023128, TC-023130..TC-023131, TC-023135..TC-023138, TC-023140..TC-023151, TC-023153..TC-023154, TC-023156..TC-023161, TC-023163..TC-023183, TC-023185..TC-023196<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-023015** (BR86_TS1_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023016 (BR86_TS1_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-023018 (BR86_TS1_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023019 (BR86_TS1_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023020 (BR86_TS1_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023022 (BR86_TS1_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023023 (BR86_TS1_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023027 (BR86_TS1_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023028 (BR86_TS1_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023029 (BR86_TS1_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023030 (BR86_TS1_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023031 (BR86_TS1_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-023033 (BR86_TS1_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023034 (BR86_TS1_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-023035 (BR86_TS1_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023036 (BR86_TS1_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023037 (BR86_TS1_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023038 (BR86_TS1_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023039 (BR86_TS1_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023040 (BR86_TS1_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023041 (BR86_TS1_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023042 (BR86_TS1_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023043 (BR86_TS1_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023044 (BR86_TS1_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023045 (BR86_TS1_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023048 (BR86_TS1_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023050 (BR86_TS1_TC27) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023051 (BR86_TS1_TC28) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023052 (BR86_TS1_TC29) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023053 (BR86_TS1_TC30) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023054 (BR86_TS1_TC31) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-023055 (BR86_TS1_TC32) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023056 (BR86_TS2_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023057 (BR86_TS2_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023059 (BR86_TS2_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023060 (BR86_TS2_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023061 (BR86_TS2_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023063 (BR86_TS2_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023064 (BR86_TS2_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023068 (BR86_TS2_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023069 (BR86_TS2_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023070 (BR86_TS2_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023071 (BR86_TS2_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023073 (BR86_TS2_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023074 (BR86_TS2_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023075 (BR86_TS2_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023076 (BR86_TS2_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023077 (BR86_TS2_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023078 (BR86_TS2_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023079 (BR86_TS2_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023080 (BR86_TS2_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023081 (BR86_TS2_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023082 (BR86_TS2_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023083 (BR86_TS2_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023085 (BR86_TS2_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023086 (BR86_TS2_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023088 (BR86_TS2_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023089 (BR86_TS3_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023090 (BR86_TS3_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023092 (BR86_TS3_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023093 (BR86_TS3_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023094 (BR86_TS3_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023096 (BR86_TS3_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023097 (BR86_TS3_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023101 (BR86_TS3_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023102 (BR86_TS3_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023103 (BR86_TS3_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023104 (BR86_TS3_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023106 (BR86_TS3_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-023107 (BR86_TS3_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023108 (BR86_TS3_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023109 (BR86_TS3_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023110 (BR86_TS3_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023111 (BR86_TS3_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023112 (BR86_TS3_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023113 (BR86_TS3_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023114 (BR86_TS3_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023115 (BR86_TS3_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023116 (BR86_TS3_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023117 (BR86_TS3_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023119 (BR86_TS3_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023120 (BR86_TS3_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023122 (BR86_TS3_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023123 (BR86_TS4_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023124 (BR86_TS4_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023126 (BR86_TS4_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023127 (BR86_TS4_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023128 (BR86_TS4_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023130 (BR86_TS4_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023131 (BR86_TS4_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023135 (BR86_TS4_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023136 (BR86_TS4_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023137 (BR86_TS4_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023138 (BR86_TS4_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023140 (BR86_TS4_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-023141 (BR86_TS4_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023142 (BR86_TS4_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023143 (BR86_TS4_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023144 (BR86_TS4_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023145 (BR86_TS4_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023146 (BR86_TS4_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023147 (BR86_TS4_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023148 (BR86_TS4_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023149 (BR86_TS4_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023150 (BR86_TS4_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023151 (BR86_TS4_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023153 (BR86_TS4_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023154 (BR86_TS4_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023156 (BR86_TS4_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023157 (BR86_TS5_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-023158 (BR86_TS5_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-023159 (BR86_TS5_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023160 (BR86_TS5_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023161 (BR86_TS5_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023163 (BR86_TS6_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023164 (BR86_TS6_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023165 (BR86_TS6_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023166 (BR86_TS6_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023167 (BR86_TS6_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023168 (BR86_TS6_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023169 (BR86_TS7_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023170 (BR86_TS7_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023171 (BR86_TS7_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023172 (BR86_TS7_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023173 (BR86_TS7_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023174 (BR86_TS7_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023175 (BR86_TS8_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023176 (BR86_TS8_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023177 (BR86_TS8_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023178 (BR86_TS8_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023179 (BR86_TS8_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023180 (BR86_TS8_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023181 (BR86_TS9_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-023182 (BR86_TS9_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-023183 (BR86_TS9_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023185 (BR86_TS10_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-023186 (BR86_TS10_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-023187 (BR86_TS10_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023188 (BR86_TS10_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-023189 (BR86_TS11_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-023190 (BR86_TS11_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-023191 (BR86_TS11_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023192 (BR86_TS11_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-023193 (BR86_TS12_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-023194 (BR86_TS12_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-023195 (BR86_TS12_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023196 (BR86_TS12_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-023015** (BR86_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023015.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023015.json>))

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
      "AccountNumber": "984290249193987359969808",
      "CardDiscretionaryBlockData": "308768500779390296744519187819542351802574707739116",
      "EncryptedPINBlockData": "55949B09E39B9299603F41BA579CF766BF22",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230151",
      "ApprovalNumber": "2GBZCC",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-023015.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023015.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-023111 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-023189, TC-023190, TC-023191, TC-023192</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-023109 (step 2), TC-023110 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-023089, TC-023090, TC-023092, TC-023093, TC-023094, TC-023096, TC-023097, TC-023101, TC-023102, TC-023103, TC-023104, TC-023106, TC-023107, TC-023107 (step 2), TC-023108, TC-023108 (step 2), TC-023109, TC-023110, TC-023111, TC-023112, TC-023112 (step 2), TC-023112 (step 3), TC-023113, TC-023113 (step 2), TC-023114, TC-023114 (step 2), TC-023114 (step 3), TC-023114 (step 4), TC-023115, TC-023115 (step 2), TC-023116, TC-023116 (step 2), TC-023117, TC-023119, TC-023120, TC-023122, TC-023169, TC-023170, TC-023171, TC-023171 (step 2), TC-023172, TC-023172 (step 2), TC-023173, TC-023174</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-023039 (step 2), TC-023077 (step 2), TC-023145 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-023181, TC-023182, TC-023183, TC-023185, TC-023186, TC-023187, TC-023188, TC-023193, TC-023194, TC-023195, TC-023196</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-023037 (step 2), TC-023038 (step 2), TC-023075 (step 2), TC-023076 (step 2), TC-023143 (step 2), TC-023144 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-023015, TC-023016, TC-023018, TC-023019, TC-023020, TC-023022, TC-023023, TC-023027, TC-023028, TC-023029, TC-023030, TC-023031, TC-023033, TC-023034, TC-023035, TC-023035 (step 2), TC-023036, TC-023036 (step 2), TC-023037, TC-023038, TC-023039, TC-023040, TC-023040 (step 2), TC-023040 (step 3), TC-023041, TC-023041 (step 2), TC-023042, TC-023042 (step 2), TC-023042 (step 3), TC-023042 (step 4), TC-023043, TC-023043 (step 2), TC-023044, TC-023044 (step 2), TC-023045, TC-023048, TC-023050, TC-023051, TC-023052, TC-023053, TC-023054, TC-023055, TC-023056, TC-023057, TC-023059, TC-023060, TC-023061, TC-023063, TC-023064, TC-023068, TC-023069, TC-023070, TC-023071, TC-023073, TC-023073 (step 2), TC-023074, TC-023074 (step 2), TC-023075, TC-023076, TC-023077, TC-023078, TC-023078 (step 2), TC-023078 (step 3), TC-023079, TC-023079 (step 2), TC-023080, TC-023080 (step 2), TC-023080 (step 3), TC-023080 (step 4), TC-023081, TC-023081 (step 2), TC-023082, TC-023082 (step 2), TC-023083, TC-023085, TC-023086, TC-023088, TC-023123, TC-023124, TC-023126, TC-023127, TC-023128, TC-023130, TC-023131, TC-023135, TC-023136, TC-023137, TC-023138, TC-023140, TC-023141, TC-023141 (step 2), TC-023142, TC-023142 (step 2), TC-023143, TC-023144, TC-023145, TC-023146, TC-023146 (step 2), TC-023146 (step 3), TC-023147, TC-023147 (step 2), TC-023148, TC-023148 (step 2), TC-023148 (step 3), TC-023148 (step 4), TC-023149, TC-023149 (step 2), TC-023150, TC-023150 (step 2), TC-023151, TC-023153, TC-023154, TC-023156, TC-023157, TC-023158, TC-023159, TC-023159 (step 2), TC-023160, TC-023160 (step 2), TC-023161, TC-023163, TC-023164, TC-023165, TC-023165 (step 2), TC-023166, TC-023166 (step 2), TC-023167, TC-023168, TC-023175, TC-023176, TC-023177, TC-023177 (step 2), TC-023178, TC-023178 (step 2), TC-023179, TC-023180</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-023015**<br>**Test case IDs:** TC-023015..TC-023016, TC-023018..TC-023020, TC-023022..TC-023023, TC-023027..TC-023031, TC-023033..TC-023045, TC-023048, TC-023050..TC-023051, TC-023056..TC-023057, TC-023059..TC-023061, TC-023063..TC-023064, TC-023068..TC-023071, TC-023073..TC-023083, TC-023085..TC-023086, TC-023088..TC-023090, TC-023092..TC-023094, TC-023096..TC-023097, TC-023101..TC-023104, TC-023106..TC-023117, TC-023119..TC-023120, TC-023122..TC-023124, TC-023126..TC-023128, TC-023130..TC-023131, TC-023135..TC-023138, TC-023140..TC-023151, TC-023153..TC-023154, TC-023156<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-023015** (BR86_TS1_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023016 (BR86_TS1_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-023018 (BR86_TS1_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023019 (BR86_TS1_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023020 (BR86_TS1_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023022 (BR86_TS1_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023023 (BR86_TS1_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023027 (BR86_TS1_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023028 (BR86_TS1_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023029 (BR86_TS1_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023030 (BR86_TS1_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023031 (BR86_TS1_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-023033 (BR86_TS1_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023034 (BR86_TS1_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-023035 (BR86_TS1_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023036 (BR86_TS1_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023037 (BR86_TS1_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023038 (BR86_TS1_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023039 (BR86_TS1_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023040 (BR86_TS1_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023041 (BR86_TS1_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023042 (BR86_TS1_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023043 (BR86_TS1_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023044 (BR86_TS1_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023045 (BR86_TS1_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023048 (BR86_TS1_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023050 (BR86_TS1_TC27) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023051 (BR86_TS1_TC28) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023056 (BR86_TS2_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023057 (BR86_TS2_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023059 (BR86_TS2_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023060 (BR86_TS2_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023061 (BR86_TS2_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023063 (BR86_TS2_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023064 (BR86_TS2_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023068 (BR86_TS2_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023069 (BR86_TS2_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023070 (BR86_TS2_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023071 (BR86_TS2_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023073 (BR86_TS2_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023074 (BR86_TS2_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023075 (BR86_TS2_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023076 (BR86_TS2_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023077 (BR86_TS2_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023078 (BR86_TS2_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023079 (BR86_TS2_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023080 (BR86_TS2_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023081 (BR86_TS2_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023082 (BR86_TS2_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023083 (BR86_TS2_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023085 (BR86_TS2_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023086 (BR86_TS2_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023088 (BR86_TS2_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023089 (BR86_TS3_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023090 (BR86_TS3_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023092 (BR86_TS3_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023093 (BR86_TS3_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023094 (BR86_TS3_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023096 (BR86_TS3_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023097 (BR86_TS3_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023101 (BR86_TS3_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023102 (BR86_TS3_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023103 (BR86_TS3_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023104 (BR86_TS3_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023106 (BR86_TS3_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-023107 (BR86_TS3_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023108 (BR86_TS3_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023109 (BR86_TS3_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023110 (BR86_TS3_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023111 (BR86_TS3_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023112 (BR86_TS3_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023113 (BR86_TS3_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023114 (BR86_TS3_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023115 (BR86_TS3_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023116 (BR86_TS3_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023117 (BR86_TS3_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023119 (BR86_TS3_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023120 (BR86_TS3_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023122 (BR86_TS3_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023123 (BR86_TS4_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023124 (BR86_TS4_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023126 (BR86_TS4_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023127 (BR86_TS4_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023128 (BR86_TS4_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023130 (BR86_TS4_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023131 (BR86_TS4_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023135 (BR86_TS4_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023136 (BR86_TS4_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023137 (BR86_TS4_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023138 (BR86_TS4_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023140 (BR86_TS4_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-023141 (BR86_TS4_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023142 (BR86_TS4_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023143 (BR86_TS4_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023144 (BR86_TS4_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023145 (BR86_TS4_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023146 (BR86_TS4_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023147 (BR86_TS4_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023148 (BR86_TS4_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023149 (BR86_TS4_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023150 (BR86_TS4_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023151 (BR86_TS4_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023153 (BR86_TS4_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023154 (BR86_TS4_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023156 (BR86_TS4_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-023015** (BR86_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023015.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023015.json>))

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
      "AccountNumber": "984290249193987359969808",
      "CardDiscretionaryBlockData": "308768500779390296744519187819542351802574707739116",
      "EncryptedPINBlockData": "55949B09E39B9299603F41BA579CF766BF22",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230151",
      "ApprovalNumber": "2GBZCC",  // ❌ ACTUAL "2GBZCC" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `2GBZCC` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-023015.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023015.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>14RW9P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023112 (step 3)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2GBZCC</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-023015, TC-023016, TC-023018, TC-023019, TC-023020, TC-023022, TC-023023, TC-023027, TC-023028, TC-023029, TC-023030, TC-023031, TC-023033, TC-023034, TC-023048, TC-023050, TC-023051</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>32U92G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023112</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3FYYYN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023113</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3N0Y85</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023038</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3YXAST</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023043</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>474YH1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023077</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4BEX4Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023041</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5PFZX4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023078</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6260WH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023082</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6SWN2B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023146 (step 3)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8X83Z3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023075</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BFZ817</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023107</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BR0FKX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023110</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C4P6EP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023040</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E34XYG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023146</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E54RKW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023037</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ECGSR8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023116</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GU6PCZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023148</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HDE7XF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023081</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HGWWO0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023079</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HSPDPN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023115</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I43TWQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023080</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J2VYW4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023145</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JEOEC0</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-023089, TC-023090, TC-023092, TC-023093, TC-023094, TC-023096, TC-023097, TC-023101, TC-023102, TC-023103, TC-023104, TC-023106, TC-023119, TC-023120, TC-023122</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KSNKW8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023111</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LPDLJF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023076</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LY1IA9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023142</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NPF50O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023045</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O627W9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023109</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OAKIEB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023035</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OJKJ3W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023144</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OOYCE9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023149</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PAYAPB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023117</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>POPDXS</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-023123, TC-023124, TC-023126, TC-023127, TC-023128, TC-023130, TC-023131, TC-023135, TC-023136, TC-023137, TC-023138, TC-023140, TC-023153, TC-023154, TC-023156</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PQ3S6V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023078 (step 3)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q00FNQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023036</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R544PX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023150</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R5AZYZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023141</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S78EDY</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-023056, TC-023057, TC-023059, TC-023060, TC-023061, TC-023063, TC-023064, TC-023068, TC-023069, TC-023070, TC-023071, TC-023085, TC-023086, TC-023088</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SUPZ92</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023147</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TAEZ2C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023143</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TCP52F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023151</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UEX4BI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023083</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UN18QG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023114</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V1KOVD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023108</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VB3AO3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023042</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W2IPPL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023074</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WC1UC8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023044</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X1FBSH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023040 (step 3)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y1NF7O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023039</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZFYO3B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-023073</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-023015**<br>**Test case IDs:** TC-023015..TC-023016, TC-023018..TC-023020, TC-023022..TC-023023, TC-023027..TC-023031, TC-023033..TC-023045, TC-023048, TC-023050..TC-023057, TC-023059..TC-023061, TC-023063..TC-023064, TC-023068..TC-023071, TC-023073..TC-023083, TC-023085..TC-023086, TC-023088, TC-023157..TC-023161, TC-023163..TC-023168, TC-023181..TC-023183, TC-023185..TC-023188<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-023015** (BR86_TS1_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023016 (BR86_TS1_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-023018 (BR86_TS1_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023019 (BR86_TS1_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023020 (BR86_TS1_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023022 (BR86_TS1_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023023 (BR86_TS1_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023027 (BR86_TS1_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023028 (BR86_TS1_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023029 (BR86_TS1_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023030 (BR86_TS1_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023031 (BR86_TS1_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-023033 (BR86_TS1_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023034 (BR86_TS1_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-023035 (BR86_TS1_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023036 (BR86_TS1_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023037 (BR86_TS1_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023038 (BR86_TS1_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023039 (BR86_TS1_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023040 (BR86_TS1_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023041 (BR86_TS1_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023042 (BR86_TS1_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023043 (BR86_TS1_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023044 (BR86_TS1_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023045 (BR86_TS1_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023048 (BR86_TS1_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023050 (BR86_TS1_TC27) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023051 (BR86_TS1_TC28) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023052 (BR86_TS1_TC29) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023053 (BR86_TS1_TC30) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023054 (BR86_TS1_TC31) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-023055 (BR86_TS1_TC32) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023056 (BR86_TS2_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023057 (BR86_TS2_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023059 (BR86_TS2_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023060 (BR86_TS2_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023061 (BR86_TS2_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023063 (BR86_TS2_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023064 (BR86_TS2_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023068 (BR86_TS2_TC8) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023069 (BR86_TS2_TC9) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023070 (BR86_TS2_TC10) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023071 (BR86_TS2_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023073 (BR86_TS2_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023074 (BR86_TS2_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023075 (BR86_TS2_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023076 (BR86_TS2_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023077 (BR86_TS2_TC16) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023078 (BR86_TS2_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023079 (BR86_TS2_TC18) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023080 (BR86_TS2_TC19) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023081 (BR86_TS2_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023082 (BR86_TS2_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023083 (BR86_TS2_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023085 (BR86_TS2_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023086 (BR86_TS2_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023088 (BR86_TS2_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023157 (BR86_TS5_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-023158 (BR86_TS5_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-023159 (BR86_TS5_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023160 (BR86_TS5_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023161 (BR86_TS5_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023163 (BR86_TS6_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023164 (BR86_TS6_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023165 (BR86_TS6_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023166 (BR86_TS6_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023167 (BR86_TS6_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023168 (BR86_TS6_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023181 (BR86_TS9_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-023182 (BR86_TS9_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-023183 (BR86_TS9_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023185 (BR86_TS10_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-023186 (BR86_TS10_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-023187 (BR86_TS10_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023188 (BR86_TS10_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-023015** (BR86_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023015.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023015.json>))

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
      "AccountNumber": "984290249193987359969808",
      "CardDiscretionaryBlockData": "308768500779390296744519187819542351802574707739116",  // ❌ ACTUAL "308768500779390296744519187819542351802574707739116" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "55949B09E39B9299603F41BA579CF766BF22",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230151",
      "ApprovalNumber": "2GBZCC",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `308768500779390296744519187819542351802574707739116` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-023015.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023015.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>000994796934647405725979575815931265720674623878879</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023071</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>011906346738460910827215876945905728790552514956041</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023055</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>031222697943514829918769822559950441326277339872944</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023054</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>047127335632883426301884079026773393258128759632124</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023079, TC-023079 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>050577168599048811434577319037136000364398566185646</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023181</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>065622439419592863404698345463942139845532306571308</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023041, TC-023041 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>089960184135324400046486963405214319317616534941479</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023057</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>170849263398905660232838193152549954813902759475216</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023083</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>176483252135126455103086127003787514237434696393927</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023016</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>190079489346671574447993288862390263730025405997496</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023045</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>210017087932526046973310434219103270985331502263948</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-023080, TC-023080 (step 2), TC-023080 (step 3), TC-023080 (step 4)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>245693514527522462421223335188754329246189407483873</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023163, TC-023168</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>253992603849238303528350058682947731537498887153839</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023051</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>255269715893182902782793498745366130543991566065183</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023037, TC-023037 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>264515377686680023742708065922422946855959094701131</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023161</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>282392674555473022924035959903199415350847110756123</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023031</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>305378128645958543615393575749056434628705359086354</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023165, TC-023165 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>308768500779390296744519187819542351802574707739116</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-023015, TC-023018, TC-023019, TC-023020, TC-023022, TC-023023, TC-023027, TC-023028, TC-023029, TC-023030, TC-023033, TC-023034, TC-023048, TC-023050</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>315799263867823929043305615597300821126260841698497</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023186</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>368113093360197854451956969960869584864273339017475</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023075, TC-023075 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>372254641767833942045555689260184671566950244609447</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023160, TC-023160 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>375917446423964755356094422161080913222356948966404</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023167</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>395818256778952585486488613136226215394973340770645</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023038, TC-023038 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>408087057744495244299693908248798051785818417901847</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023077</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>417910144423339391626928441527839724031569159968017</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023182</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>494083646560919593400234713461559028927561270174877</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-023042, TC-023042 (step 2), TC-023042 (step 3), TC-023042 (step 4)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>518677627750484363702908694198596809285358051444555</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023185, TC-023188</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>529466242909460900225497758530446725691111832321208</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023074, TC-023074 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>541299722648943559076703790966919189900978527933748</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023166, TC-023166 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>541808482642976586766876826140398134233407830844570</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023043, TC-023043 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>553712352209509452783899115623733128560776060697247</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023039 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>556823568140735966920803854294074104771249847047630</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023076, TC-023076 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>579244337153764256084954503713906870049389715544510</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023158</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>594787506938960005554397380969626353119036278982634</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023035, TC-023035 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596816143252358085685159512668706591228086944475998</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023036, TC-023036 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>597364193226301431202824289278784487697153462292836</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023052</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>631258944652893705595890492946102822085203953332332</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023187</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>661609874046659598847017919210264382218635321653205</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023082, TC-023082 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>725110684746338932491087397643445352068030092163691</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023039</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>747086665208729613785815296468032949189578322496688</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023077 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>761251765742540530905180869334896203432223431252609</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023164</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>765134682887448755247577645856109201549642528712823</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023081, TC-023081 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>836916723717768290190309311377028249858226186928024</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023044, TC-023044 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>850558677795372370968223852352835213361961002460863</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023159, TC-023159 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>862769101443375553020246886830291418941111874980004</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023053</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>874293168193653534311143214702879768223648609981410</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-023073, TC-023073 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>894144933920838060633336772987027651557392498050827</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023078, TC-023078 (step 2), TC-023078 (step 3)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>947913413769029328446842725770205496227855946630525</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023157</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>963010388928711845857308607619891040820717481255017</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-023040, TC-023040 (step 2), TC-023040 (step 3)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>981672985051417296484319367271754107814983785025597</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-023183</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>997880394974169179847602267131673579785574908380975</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-023056, TC-023059, TC-023060, TC-023061, TC-023063, TC-023064, TC-023068, TC-023069, TC-023070, TC-023085, TC-023086, TC-023088</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-023043**<br>**Test case IDs:** TC-023043..TC-023045, TC-023081..TC-023083, TC-023115..TC-023117, TC-023149..TC-023151, TC-023160..TC-023161, TC-023166..TC-023167, TC-023172..TC-023173, TC-023178..TC-023179, TC-023183, TC-023187, TC-023191, TC-023195<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-023043** (BR86_TS1_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023044 (BR86_TS1_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023045 (BR86_TS1_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023081 (BR86_TS2_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023082 (BR86_TS2_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023083 (BR86_TS2_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023115 (BR86_TS3_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023116 (BR86_TS3_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023117 (BR86_TS3_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023149 (BR86_TS4_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023150 (BR86_TS4_TC22) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023151 (BR86_TS4_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023160 (BR86_TS5_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023161 (BR86_TS5_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023166 (BR86_TS6_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023167 (BR86_TS6_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023172 (BR86_TS7_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023173 (BR86_TS7_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023178 (BR86_TS8_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023179 (BR86_TS8_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023183 (BR86_TS9_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023187 (BR86_TS10_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023191 (BR86_TS11_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023195 (BR86_TS12_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-023043** (BR86_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023043.step1.purchase.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023043.step1.purchase.json>))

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
      "AccountNumber": "914987885763289351224027",
      "CardDiscretionaryBlockData": "541808482642976586766876826140398134233407830844570",
      "EncryptedPINBlockData": "CF076FDCBC8AD81DFD22C80891529442357C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230431",
      "ApprovalNumber": "3YXAST",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-023043.step2.reversal.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023043.step2.reversal.json>))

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
      "AccountNumber": "914987885763289351224027",
      "CardDiscretionaryBlockData": "541808482642976586766876826140398134233407830844570",
      "EncryptedPINBlockData": "BCBFEDF87153ACA1C8AEA38DC23E866DEC9A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230431",
      "ApprovalNumber": "677HS9",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-023043.step3.totals.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023043.step3.totals.json>))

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
      "HardwareVersion": "J86P35M4",
      "SoftwareVersion": "ZNAAHW92",
      "FirmwareVersion": "D5FBBV7R",
      "SequenceNumber": "230432",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-023043.step3.totals.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023043.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-023043 (step 3), TC-023044 (step 3), TC-023045 (step 2), TC-023081 (step 3), TC-023082 (step 3), TC-023083 (step 2), TC-023115 (step 3), TC-023116 (step 3), TC-023117 (step 2), TC-023149 (step 3), TC-023150 (step 3), TC-023151 (step 2), TC-023160 (step 3), TC-023161 (step 2), TC-023166 (step 3), TC-023167 (step 2), TC-023172 (step 3), TC-023173 (step 2), TC-023178 (step 3), TC-023179 (step 2), TC-023183 (step 2), TC-023187 (step 2), TC-023191 (step 2), TC-023195 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-023031**<br>**Test case IDs:** TC-023031, TC-023071, TC-023104, TC-023138<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-023031** (BR86_TS1_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-023071 (BR86_TS2_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023104 (BR86_TS3_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023138 (BR86_TS4_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-023031** (BR86_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023031.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023031.json>))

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
      "AccountNumber": "382723232420307271294521",
      "CardDiscretionaryBlockData": "282392674555473022924035959903199415350847110756123",
      "EncryptedPINBlockData": "02A343301D29E883A5BC0AA6A141FB20EAC6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230311",
      "ApprovalNumber": "2GBZCC",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "7764233775",
      "WICDiscountAmount": "0000000000000000000000000000000022856414",  // ❌ ACTUAL "0000000000000000000000000000000022856414" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "QNEA0N4GBE0UIRGFTIEAJ026XEQL7P09Y6HRUG4EUFR8EDUEC3SBWBASLJ3LGAG3SSPOIVG4GNCUNLGIRJ2MYEEN3OCY2JGE6K95YZMEV1R2RQA78D8OIZBO4U0X8AM591K14XCLIDEAAF99329UE0CBTWQ7I7UQMN9N1RN8N875ZEDB6DYJQZL5TIVS3STCSPNOOHH7A5092QMGGVZNGB9E62J60MDYEU0ZC4N8WM5BG3BDN0SDHD303PG2RHVVWO9MIIQX3DWD8IC43B3IG3UP8YYATCMWJRFBVCDAPU4U4W51JQ7ZRVPN2GGOE0R0U202L1YHXULW9VIJPD4CMV555K7YOJEG1CCC59FQBT6H2I31OU058FSHYZ3P30XUYHP06CKUERHQYYFYIO36EX1MSEC7I0HEYZV2OVCY66HMQ6Y6QZLCBWJNC75X3E5BJG7H8XWZRD2TI814J471HPZZ8MEMC9YQTOHAT164SVMJHO4DCA5BOS3QCIOBBFEJIBZ2317QUGMWMEK5MZ735JH3QH2J54CG94JVVPH1BGQ9I4MURYPBIZN3WCJHXJMQNI69W6WC89KKBTDTQE2UK0RSX6AAR8FWU93CLLP9XM6PR6KT74D7JSI4U2GW47S7062Y3S53D93DADJSJRWXJ5XDHSQPCLWE4LNBJLFB49M8CNVF0AINYN8OXBL4D62PV4Y2LJ9CVW4DYLUZRFEPZ766AX8T1YP54T22MAII3YKLTCUVE1U7G47DPX9ZKTIXMEDEDGX1BWQZ1DE9VR60QQHM6W0YGA5JJ9KZWAYB3RX5TUZG69CD9YWURX1L4U0LYBAYL3K5DSZHWQNV9AJZOUMS2WK0A4WDU3OL0QL42AZ5YYOLFJXILWKHFOIMJYVB2RZRYKPVLOF9OTWNBZPKL94XBP2WKP3SLG6UOLIWHNN8QRBWB2LL93Q0182XXAJT81ET69KBMC9COCVYDSK0F1J04IHY6NW4DZA1684PLRR6NJ73RFYCHO95TI5MBXFWHS320BW3KOVRMD55PLHSC47UCZOOQHPO6I8P21Z0RD32IZ9N00RRKH0VO4TMEG0UYMRMCHA5VHLW5N3I9VSVTF5IQRI3TU8L96UNSGI6R4T8YHDUY98Y8J9C7BS9U6JNT8INACJSVRGB7WDGC6GQDQ1BZ4S09CS8O3ARH1HMO520CL8MJHLGK2B60JSX4QKJ6OAIF630QD08TSDT6856DC6HE9ASNKZT5UNCUOTJHFKEBQIIX7TIARZL57D00CYYYQSKUX0O3TPJIZ5YK4N4DTX93AD33LY8QADKDZVDOQEE2GPEMMTBPIERNXXS966M9E1KF9HAYU1K0NW46AG8IN68AJFAVBFRFWMBPMSDLR6BB7M7ILJK1U7QWXJ41EKI7OBB30ZPAOKJEKCWV8GZX3HFX8QESGI38SMBZ1Z6HZ4U8B4X1219D6NLY0TB0YOTLXP9S41ZCHAQLTW9AQOFKQG3RIUCCY6TAWOS3GBEYCMWAL3UOH61E6BLONTJYF0W65RM9ACPAIJ8EUAR5JVP7I7LWGZJMJZYK0L7AI0BWFQWCA7CMT947W3CQQ8QPLFI9ASIYT7IU2KPDOO053DUDQSKJDZX0UVIN3K8L4OVGECP96PE5MFH4VOGJ4LR7PTLXQGV0E5WIOCIDYEFRZ394CKASF2QSXDKD417VECDVEPMNBKYHZ8CXKIAXYDZEDUG1GF1DNZZAXGTM1HU9DJADYTVLUWW6YW7U0LFQGC0R250QPDIJPZDAARO3WMHU08LLNW86V3CE8QPNS7N5XV94T2CLQ4ZVWF0YPKX3ERXOBHLODEMTB9WQF0UFRDLRB6291QY8T22JY10P3LFR2E8X0BMQHR0VKKA02IJ1DRSI1PEG36DZPS2M3QZKBCHZFMPUV5WS90D4G9DZCP895UAELA142PPZ4U1Y1OG4AGV2JM6B6B47ZJ0DTCODRJVQ9DQ5FJDGKCIBSX205S1PFMBTQP4U0B2RHDHKJDC73R7YM03XQCT2L60UB21ZQC7XCDR8C3YBTZ9AX8OFLFSBXKPRUKKSI0VOGPJC6MR582P8Y4CUU1DM0FTX719EBBFCJJCFE51VHF5LWJHPQ8YNQV475B9P74KA136TNQJV4JLAEKLAQCU3MEP8LMDADUTSWCTU8TDPYJZIF71P8CJVQV3ZLGWTF5A99L6D1X61URI3Z66QC6POGA2R3P75A3K959L878BXB9G46MTTJLR7R3PLVRU3W7WOARNE681VVGHPDF5XRDSI5M2R81OHBHLAV3PPGPZ38I8OEEBNPAXUWB5RV21H4TSSWHUH0B3REB3FVBKV6JTWP23W9CZDGDEKL6W7BEJKRN0HYKMTIOTV7CCFFBW3RKTRSQLKOHOA7CHOLZOKT2MW0750VCA996A5EN20IQWPNHB6NHKV8IVA3DTTFW0NLDZV21BOMFBW9TYULTG9TAPLKSBVITWPUWLRLDAANNEV8NLLMOBMSGIBEFLQ6RY8WIFDUZCDUI4KKWUR16PYZF4FJXRBOU81EJ2GFMED32UI4V90Q349IEC1UGN521E20GCSZ0ZCQD5FM7DBNZ4CHC5BFBIYERHHV0RGHS1PUZI19Y9MBVFDWHRWR27Y50BUHC8QMRH4H1CF0GPFU3NHQZQ1I3TOME1CN9CHAX631Z67YECJLN6NP6QL8T7V1NQ8DI8620WLVE3CPRDUC26Y7OYVASTJKOLV2TC6N44BYJQPP8Y6V694EH9HRWJ207AOUL98ADLL7JW8MHFZBLHLESZ4XHFKWYI8FPGVNGC8NKB8UAF985CXTC3U1DQFMKZ2Z406YN96QA3XJPP5EAGUPF8YF4OW7C7JTAFC7T6LDUROISCFN3J5II9CFIRP213ITF4T6DAPGYACOJW0O61SQC3TGN1S4RS5QNIXA3MB66KER8SGW2NBD9CN6B5XWWOVNM66VKOFSC5HC4JZYWBF07KGYJUWER40",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000022856414` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-023031.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023031.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000008747111</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-023071</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000022856414</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-023031</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000032782261</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-023138</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000069914847</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-023104</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-023031**<br>**Test case IDs:** TC-023031, TC-023071, TC-023104, TC-023138<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-023031** (BR86_TS1_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-023071 (BR86_TS2_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023104 (BR86_TS3_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-023138 (BR86_TS4_TC11) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-023031** (BR86_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023031.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023031.json>))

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
      "AccountNumber": "382723232420307271294521",
      "CardDiscretionaryBlockData": "282392674555473022924035959903199415350847110756123",
      "EncryptedPINBlockData": "02A343301D29E883A5BC0AA6A141FB20EAC6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230311",
      "ApprovalNumber": "2GBZCC",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "7764233775",
      "WICDiscountAmount": "0000000000000000000000000000000022856414",
      "WICProductData": "QNEA0N4GBE0UIRGFTIEAJ026XEQL7P09Y6HRUG4EUFR8EDUEC3SBWBASLJ3LGAG3SSPOIVG4GNCUNLGIRJ2MYEEN3OCY2JGE6K95YZMEV1R2RQA78D8OIZBO4U0X8AM591K14XCLIDEAAF99329UE0CBTWQ7I7UQMN9N1RN8N875ZEDB6DYJQZL5TIVS3STCSPNOOHH7A5092QMGGVZNGB9E62J60MDYEU0ZC4N8WM5BG3BDN0SDHD303PG2RHVVWO9MIIQX3DWD8IC43B3IG3UP8YYATCMWJRFBVCDAPU4U4W51JQ7ZRVPN2GGOE0R0U202L1YHXULW9VIJPD4CMV555K7YOJEG1CCC59FQBT6H2I31OU058FSHYZ3P30XUYHP06CKUERHQYYFYIO36EX1MSEC7I0HEYZV2OVCY66HMQ6Y6QZLCBWJNC75X3E5BJG7H8XWZRD2TI814J471HPZZ8MEMC9YQTOHAT164SVMJHO4DCA5BOS3QCIOBBFEJIBZ2317QUGMWMEK5MZ735JH3QH2J54CG94JVVPH1BGQ9I4MURYPBIZN3WCJHXJMQNI69W6WC89KKBTDTQE2UK0RSX6AAR8FWU93CLLP9XM6PR6KT74D7JSI4U2GW47S7062Y3S53D93DADJSJRWXJ5XDHSQPCLWE4LNBJLFB49M8CNVF0AINYN8OXBL4D62PV4Y2LJ9CVW4DYLUZRFEPZ766AX8T1YP54T22MAII3YKLTCUVE1U7G47DPX9ZKTIXMEDEDGX1BWQZ1DE9VR60QQHM6W0YGA5JJ9KZWAYB3RX5TUZG69CD9YWURX1L4U0LYBAYL3K5DSZHWQNV9AJZOUMS2WK0A4WDU3OL0QL42AZ5YYOLFJXILWKHFOIMJYVB2RZRYKPVLOF9OTWNBZPKL94XBP2WKP3SLG6UOLIWHNN8QRBWB2LL93Q0182XXAJT81ET69KBMC9COCVYDSK0F1J04IHY6NW4DZA1684PLRR6NJ73RFYCHO95TI5MBXFWHS320BW3KOVRMD55PLHSC47UCZOOQHPO6I8P21Z0RD32IZ9N00RRKH0VO4TMEG0UYMRMCHA5VHLW5N3I9VSVTF5IQRI3TU8L96UNSGI6R4T8YHDUY98Y8J9C7BS9U6JNT8INACJSVRGB7WDGC6GQDQ1BZ4S09CS8O3ARH1HMO520CL8MJHLGK2B60JSX4QKJ6OAIF630QD08TSDT6856DC6HE9ASNKZT5UNCUOTJHFKEBQIIX7TIARZL57D00CYYYQSKUX0O3TPJIZ5YK4N4DTX93AD33LY8QADKDZVDOQEE2GPEMMTBPIERNXXS966M9E1KF9HAYU1K0NW46AG8IN68AJFAVBFRFWMBPMSDLR6BB7M7ILJK1U7QWXJ41EKI7OBB30ZPAOKJEKCWV8GZX3HFX8QESGI38SMBZ1Z6HZ4U8B4X1219D6NLY0TB0YOTLXP9S41ZCHAQLTW9AQOFKQG3RIUCCY6TAWOS3GBEYCMWAL3UOH61E6BLONTJYF0W65RM9ACPAIJ8EUAR5JVP7I7LWGZJMJZYK0L7AI0BWFQWCA7CMT947W3CQQ8QPLFI9ASIYT7IU2KPDOO053DUDQSKJDZX0UVIN3K8L4OVGECP96PE5MFH4VOGJ4LR7PTLXQGV0E5WIOCIDYEFRZ394CKASF2QSXDKD417VECDVEPMNBKYHZ8CXKIAXYDZEDUG1GF1DNZZAXGTM1HU9DJADYTVLUWW6YW7U0LFQGC0R250QPDIJPZDAARO3WMHU08LLNW86V3CE8QPNS7N5XV94T2CLQ4ZVWF0YPKX3ERXOBHLODEMTB9WQF0UFRDLRB6291QY8T22JY10P3LFR2E8X0BMQHR0VKKA02IJ1DRSI1PEG36DZPS2M3QZKBCHZFMPUV5WS90D4G9DZCP895UAELA142PPZ4U1Y1OG4AGV2JM6B6B47ZJ0DTCODRJVQ9DQ5FJDGKCIBSX205S1PFMBTQP4U0B2RHDHKJDC73R7YM03XQCT2L60UB21ZQC7XCDR8C3YBTZ9AX8OFLFSBXKPRUKKSI0VOGPJC6MR582P8Y4CUU1DM0FTX719EBBFCJJCFE51VHF5LWJHPQ8YNQV475B9P74KA136TNQJV4JLAEKLAQCU3MEP8LMDADUTSWCTU8TDPYJZIF71P8CJVQV3ZLGWTF5A99L6D1X61URI3Z66QC6POGA2R3P75A3K959L878BXB9G46MTTJLR7R3PLVRU3W7WOARNE681VVGHPDF5XRDSI5M2R81OHBHLAV3PPGPZ38I8OEEBNPAXUWB5RV21H4TSSWHUH0B3REB3FVBKV6JTWP23W9CZDGDEKL6W7BEJKRN0HYKMTIOTV7CCFFBW3RKTRSQLKOHOA7CHOLZOKT2MW0750VCA996A5EN20IQWPNHB6NHKV8IVA3DTTFW0NLDZV21BOMFBW9TYULTG9TAPLKSBVITWPUWLRLDAANNEV8NLLMOBMSGIBEFLQ6RY8WIFDUZCDUI4KKWUR16PYZF4FJXRBOU81EJ2GFMED32UI4V90Q349IEC1UGN521E20GCSZ0ZCQD5FM7DBNZ4CHC5BFBIYERHHV0RGHS1PUZI19Y9MBVFDWHRWR27Y50BUHC8QMRH4H1CF0GPFU3NHQZQ1I3TOME1CN9CHAX631Z67YECJLN6NP6QL8T7V1NQ8DI8620WLVE3CPRDUC26Y7OYVASTJKOLV2TC6N44BYJQPP8Y6V694EH9HRWJ207AOUL98ADLL7JW8MHFZBLHLESZ4XHFKWYI8FPGVNGC8NKB8UAF985CXTC3U1DQFMKZ2Z406YN96QA3XJPP5EAGUPF8YF4OW7C7JTAFC7T6LDUROISCFN3J5II9CFIRP213ITF4T6DAPGYACOJW0O61SQC3TGN1S4RS5QNIXA3MB66KER8SGW2NBD9CN6B5XWWOVNM66VKOFSC5HC4JZYWBF07KGYJUWER40",  // ❌ ACTUAL "QNEA0N4GBE0UIRGFTIEAJ026XEQL7P09Y6HRUG4EUFR8EDUEC3SBWBASLJ3LGAG3SSPOIVG4GNCUNLGIRJ2MYEEN3OCY2JGE6K95YZMEV1R2RQA78D8OIZBO4U0X8AM591K14XCLIDEAAF99329UE0CBTWQ7I7UQMN9N1RN8N875ZEDB6DYJQZL5TIVS3STCSPNOOHH7A5092QMGGVZNGB9E62J60MDYEU0ZC4N8WM5BG3BDN0SDHD303PG2RHVVWO9MIIQX3DWD8IC43B3IG3UP8YYATCMWJRFBVCDAPU4U4W51JQ7ZRVPN2GGOE0R0U202L1YHXULW9VIJPD4CMV555K7YOJEG1CCC59FQBT6H2I31OU058FSHYZ3P30XUYHP06CKUERHQYYFYIO36EX1MSEC7I0HEYZV2OVCY66HMQ6Y6QZLCBWJNC75X3E5BJG7H8XWZRD2TI814J471HPZZ8MEMC9YQTOHAT164SVMJHO4DCA5BOS3QCIOBBFEJIBZ2317QUGMWMEK5MZ735JH3QH2J54CG94JVVPH1BGQ9I4MURYPBIZN3WCJHXJMQNI69W6WC89KKBTDTQE2UK0RSX6AAR8FWU93CLLP9XM6PR6KT74D7JSI4U2GW47S7062Y3S53D93DADJSJRWXJ5XDHSQPCLWE4LNBJLFB49M8CNVF0AINYN8OXBL4D62PV4Y2LJ9CVW4DYLUZRFEPZ766AX8T1YP54T22MAII3YKLTCUVE1U7G47DPX9ZKTIXMEDEDGX1BWQZ1DE9VR60QQHM6W0YGA5JJ9KZWAYB3RX5TUZG69CD9YWURX1L4U0LYBAYL3K5DSZHWQNV9AJZOUMS2WK0A4WDU3OL0QL42AZ5YYOLFJXILWKHFOIMJYVB2RZRYKPVLOF9OTWNBZPKL94XBP2WKP3SLG6UOLIWHNN8QRBWB2LL93Q0182XXAJT81ET69KBMC9COCVYDSK0F1J04IHY6NW4DZA1684PLRR6NJ73RFYCHO95TI5MBXFWHS320BW3KOVRMD55PLHSC47UCZOOQHPO6I8P21Z0RD32IZ9N00RRKH0VO4TMEG0UYMRMCHA5VHLW5N3I9VSVTF5IQRI3TU8L96UNSGI6R4T8YHDUY98Y8J9C7BS9U6JNT8INACJSVRGB7WDGC6GQDQ1BZ4S09CS8O3ARH1HMO520CL8MJHLGK2B60JSX4QKJ6OAIF630QD08TSDT6856DC6HE9ASNKZT5UNCUOTJHFKEBQIIX7TIARZL57D00CYYYQSKUX0O3TPJIZ5YK4N4DTX93AD33LY8QADKDZVDOQEE2GPEMMTBPIERNXXS966M9E1KF9HAYU1K0NW46AG8IN68AJFAVBFRFWMBPMSDLR6BB7M7ILJK1U7QWXJ41EKI7OBB30ZPAOKJEKCWV8GZX3HFX8QESGI38SMBZ1Z6HZ4U8B4X1219D6NLY0TB0YOTLXP9S41ZCHAQLTW9AQOFKQG3RIUCCY6TAWOS3GBEYCMWAL3UOH61E6BLONTJYF0W65RM9ACPAIJ8EUAR5JVP7I7LWGZJMJZYK0L7AI0BWFQWCA7CMT947W3CQQ8QPLFI9ASIYT7IU2KPDOO053DUDQSKJDZX0UVIN3K8L4OVGECP96PE5MFH4VOGJ4LR7PTLXQGV0E5WIOCIDYEFRZ394CKASF2QSXDKD417VECDVEPMNBKYHZ8CXKIAXYDZEDUG1GF1DNZZAXGTM1HU9DJADYTVLUWW6YW7U0LFQGC0R250QPDIJPZDAARO3WMHU08LLNW86V3CE8QPNS7N5XV94T2CLQ4ZVWF0YPKX3ERXOBHLODEMTB9WQF0UFRDLRB6291QY8T22JY10P3LFR2E8X0BMQHR0VKKA02IJ1DRSI1PEG36DZPS2M3QZKBCHZFMPUV5WS90D4G9DZCP895UAELA142PPZ4U1Y1OG4AGV2JM6B6B47ZJ0DTCODRJVQ9DQ5FJDGKCIBSX205S1PFMBTQP4U0B2RHDHKJDC73R7YM03XQCT2L60UB21ZQC7XCDR8C3YBTZ9AX8OFLFSBXKPRUKKSI0VOGPJC6MR582P8Y4CUU1DM0FTX719EBBFCJJCFE51VHF5LWJHPQ8YNQV475B9P74KA136TNQJV4JLAEKLAQCU3MEP8LMDADUTSWCTU8TDPYJZIF71P8CJVQV3ZLGWTF5A99L6D1X61URI3Z66QC6POGA2R3P75A3K959L878BXB9G46MTTJLR7R3PLVRU3W7WOARNE681VVGHPDF5XRDSI5M2R81OHBHLAV3PPGPZ38I8OEEBNPAXUWB5RV21H4TSSWHUH0B3REB3FVBKV6JTWP23W9CZDGDEKL6W7BEJKRN0HYKMTIOTV7CCFFBW3RKTRSQLKOHOA7CHOLZOKT2MW0750VCA996A5EN20IQWPNHB6NHKV8IVA3DTTFW0NLDZV21BOMFBW9TYULTG9TAPLKSBVITWPUWLRLDAANNEV8NLLMOBMSGIBEFLQ6RY8WIFDUZCDUI4KKWUR16PYZF4FJXRBOU81EJ2GFMED32UI4V90Q349IEC1UGN521E20GCSZ0ZCQD5FM7DBNZ4CHC5BFBIYERHHV0RGHS1PUZI19Y9MBVFDWHRWR27Y50BUHC8QMRH4H1CF0GPFU3NHQZQ1I3TOME1CN9CHAX631Z67YECJLN6NP6QL8T7V1NQ8DI8620WLVE3CPRDUC26Y7OYVASTJKOLV2TC6N44BYJQPP8Y6V694EH9HRWJ207AOUL98ADLL7JW8MHFZBLHLESZ4XHFKWYI8FPGVNGC8NKB8UAF985CXTC3U1DQFMKZ2Z406YN96QA3XJPP5EAGUPF8YF4OW7C7JTAFC7T6LDUROISCFN3J5II9CFIRP213ITF4T6DAPGYACOJW0O61SQC3TGN1S4RS5QNIXA3MB66KER8SGW2NBD9CN6B5XWWOVNM66VKOFSC5HC4JZYWBF07KGYJUWER40" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `QNEA0N4GBE0UIRGFTIEAJ026XEQL7P09Y6HRUG4EUFR8EDUEC3SBWBASLJ3LGAG3SSPOIVG4GNCUNLGIRJ2MYEEN3OCY2JGE6K95YZMEV1R2RQA78D8OIZBO4U0X8AM591K14XCLIDEAAF99329UE0CBTWQ7I7UQMN9N1RN8N875ZEDB6DYJQZL5TIVS3STCSPNOOHH7A5092QMGGVZNGB9E62J60MDYEU0ZC4N8WM5BG3BDN0SDHD303PG2RHVVWO9MIIQX3DWD8IC43B3IG3UP8YYATCMWJRFBVCDAPU4U4W51JQ7ZRVPN2GGOE0R0U202L1YHXULW9VIJPD4CMV555K7YOJEG1CCC59FQBT6H2I31OU058FSHYZ3P30XUYHP06CKUERHQYYFYIO36EX1MSEC7I0HEYZV2OVCY66HMQ6Y6QZLCBWJNC75X3E5BJG7H8XWZRD2TI814J471HPZZ8MEMC9YQTOHAT164SVMJHO4DCA5BOS3QCIOBBFEJIBZ2317QUGMWMEK5MZ735JH3QH2J54CG94JVVPH1BGQ9I4MURYPBIZN3WCJHXJMQNI69W6WC89KKBTDTQE2UK0RSX6AAR8FWU93CLLP9XM6PR6KT74D7JSI4U2GW47S7062Y3S53D93DADJSJRWXJ5XDHSQPCLWE4LNBJLFB49M8CNVF0AINYN8OXBL4D62PV4Y2LJ9CVW4DYLUZRFEPZ766AX8T1YP54T22MAII3YKLTCUVE1U7G47DPX9ZKTIXMEDEDGX1BWQZ1DE9VR60QQHM6W0YGA5JJ9KZWAYB3RX5TUZG69CD9YWURX1L4U0LYBAYL3K5DSZHWQNV9AJZOUMS2WK0A4WDU3OL0QL42AZ5YYOLFJXILWKHFOIMJYVB2RZRYKPVLOF9OTWNBZPKL94XBP2WKP3SLG6UOLIWHNN8QRBWB2LL93Q0182XXAJT81ET69KBMC9COCVYDSK0F1J04IHY6NW4DZA1684PLRR6NJ73RFYCHO95TI5MBXFWHS320BW3KOVRMD55PLHSC47UCZOOQHPO6I8P21Z0RD32IZ9N00RRKH0VO4TMEG0UYMRMCHA5VHLW5N3I9VSVTF5IQRI3TU8L96UNSGI6R4T8YHDUY98Y8J9C7BS9U6JNT8INACJSVRGB7WDGC6GQDQ1BZ4S09CS8O3ARH1HMO520CL8MJHLGK2B60JSX4QKJ6OAIF630QD08TSDT6856DC6HE9ASNKZT5UNCUOTJHFKEBQIIX7TIARZL57D00CYYYQSKUX0O3TPJIZ5YK4N4DTX93AD33LY8QADKDZVDOQEE2GPEMMTBPIERNXXS966M9E1KF9HAYU1K0NW46AG8IN68AJFAVBFRFWMBPMSDLR6BB7M7ILJK1U7QWXJ41EKI7OBB30ZPAOKJEKCWV8GZX3HFX8QESGI38SMBZ1Z6HZ4U8B4X1219D6NLY0TB0YOTLXP9S41ZCHAQLTW9AQOFKQG3RIUCCY6TAWOS3GBEYCMWAL3UOH61E6BLONTJYF0W65RM9ACPAIJ8EUAR5JVP7I7LWGZJMJZYK0L7AI0BWFQWCA7CMT947W3CQQ8QPLFI9ASIYT7IU2KPDOO053DUDQSKJDZX0UVIN3K8L4OVGECP96PE5MFH4VOGJ4LR7PTLXQGV0E5WIOCIDYEFRZ394CKASF2QSXDKD417VECDVEPMNBKYHZ8CXKIAXYDZEDUG1GF1DNZZAXGTM1HU9DJADYTVLUWW6YW7U0LFQGC0R250QPDIJPZDAARO3WMHU08LLNW86V3CE8QPNS7N5XV94T2CLQ4ZVWF0YPKX3ERXOBHLODEMTB9WQF0UFRDLRB6291QY8T22JY10P3LFR2E8X0BMQHR0VKKA02IJ1DRSI1PEG36DZPS2M3QZKBCHZFMPUV5WS90D4G9DZCP895UAELA142PPZ4U1Y1OG4AGV2JM6B6B47ZJ0DTCODRJVQ9DQ5FJDGKCIBSX205S1PFMBTQP4U0B2RHDHKJDC73R7YM03XQCT2L60UB21ZQC7XCDR8C3YBTZ9AX8OFLFSBXKPRUKKSI0VOGPJC6MR582P8Y4CUU1DM0FTX719EBBFCJJCFE51VHF5LWJHPQ8YNQV475B9P74KA136TNQJV4JLAEKLAQCU3MEP8LMDADUTSWCTU8TDPYJZIF71P8CJVQV3ZLGWTF5A99L6D1X61URI3Z66QC6POGA2R3P75A3K959L878BXB9G46MTTJLR7R3PLVRU3W7WOARNE681VVGHPDF5XRDSI5M2R81OHBHLAV3PPGPZ38I8OEEBNPAXUWB5RV21H4TSSWHUH0B3REB3FVBKV6JTWP23W9CZDGDEKL6W7BEJKRN0HYKMTIOTV7CCFFBW3RKTRSQLKOHOA7CHOLZOKT2MW0750VCA996A5EN20IQWPNHB6NHKV8IVA3DTTFW0NLDZV21BOMFBW9TYULTG9TAPLKSBVITWPUWLRLDAANNEV8NLLMOBMSGIBEFLQ6RY8WIFDUZCDUI4KKWUR16PYZF4FJXRBOU81EJ2GFMED32UI4V90Q349IEC1UGN521E20GCSZ0ZCQD5FM7DBNZ4CHC5BFBIYERHHV0RGHS1PUZI19Y9MBVFDWHRWR27Y50BUHC8QMRH4H1CF0GPFU3NHQZQ1I3TOME1CN9CHAX631Z67YECJLN6NP6QL8T7V1NQ8DI8620WLVE3CPRDUC26Y7OYVASTJKOLV2TC6N44BYJQPP8Y6V694EH9HRWJ207AOUL98ADLL7JW8MHFZBLHLESZ4XHFKWYI8FPGVNGC8NKB8UAF985CXTC3U1DQFMKZ2Z406YN96QA3XJPP5EAGUPF8YF4OW7C7JTAFC7T6LDUROISCFN3J5II9CFIRP213ITF4T6DAPGYACOJW0O61SQC3TGN1S4RS5QNIXA3MB66KER8SGW2NBD9CN6B5XWWOVNM66VKOFSC5HC4JZYWBF07KGYJUWER40` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'QNEA'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-023031.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023031.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>B48I74MS1NBYV1YVYVTAL8YLW96AWJ42FNHBDQ0CCS9PDD9XLO03IHC0T91TP4C48SRZ2CO5AKOAXFEAX87L7Q767BMPK2KI5DL92INX02G0RIU28FX9FUSYPF04DZI3A1FBX2JYQQSWIFVFUDTMRMBN6I8HXQI2V82XQC2NOIKSNRWLEZL72L8K0CZN1USOI1MKATGKFCSHJQVYLBGZHLDCRYP7RK09BVVNTWZ0SF5SW6XW08M9CZSIO9CHR2I4GNNZN6EDIJ3KU9IH4KQ41ZQBXT5QX740M2UYCM028SDNDU4O3I14FE98HDAW7IL8JBDAEJ3UG5RHJBTW352YTYWFMA3LGOPH76E8MS6O62FEDRQR3MNDGFMOT8Z7T18J87MIGFKKR49BLOQW1YXRD297JL76YU05EOSKPT96S88ZI7MFYLS8HW8BJYLDM97NCLNT2K6P0XFYZTR2TG85F2DT0I50JD4UAB1AVZ80Z804KWWEDPNU5GFJ4JOPYMB6JV6HF0R3CXNOLU2ZHWXXBVNJFA4E5COMK5ICYGGA5HTD8QQ9Z8LCSEZPVOKZZI8UHEF76YLSDNWTRJ325NVQ3NCC9RSR7829B472BD21QW6DNB88GMFUJDWX2NYL8HC82YYEP2PJCOW1KB43KAK1E18TN6AM9AMA33TSC6G12KKH6RAMATS6O7FK08FTCD3WA4SPA957DJT5ON6QCB4KGLIMLP4DJ4ZFK8IFW1M86LQAB8QLCN5W5SRIVYQGMQ1YT8YPCUHSLEJK7KI2S4EFUREK0BPLYN1UCEC53TX7RS4WP2MSJY8YLSTBTM1QI4GDQJ0EEB5Q251Q622U2WVPXFDXOQRQRIQBF6P1FCOLIKYQ0255JP6U1PMOWS1BVX4DP0JYFUNS2NHODJHORHRLIGJ4NIVESDIAGZO32S6XIZEJ6JBV7D28X5TIHGNSPBV8SITR3W5HP9ML76LA38A9AL4JVN5I6Q835935E58XXY9PVPUM2J9ETTURCGSLW7OM1VGE4MTX5FJNU4493QX1236ZW2ZP5BGB3C84QLTIIS14TSG2QT4QXSO42BRSG7NAPBQS6SQPIW00MA0UFIZ6T8WQ7R8Q81FZDU1ABLZ0EP5TNFY466M4RNRHPMUCJ3SKU2URH38JT5V2HGHSE0IHVJDYFDXT0A1PENMMIMS98A7YYWWJOXHDM54L0RY3RPQVGCPRDW29JWS19ZZGEARLWC2VG9EBQHFBZWOHVTNP79PIYZBRF8LCSDQ4NIVF6A7LDSNHCFF4N9HB974TD5VTIARKL6HQS92LSJY8GDUB6DUGOQHAQM9BO9V4MDBR1LTN15WGDDA5LMZ1E663NPYBG54CSVXONPRJ941XQEACE1T2QAZ7RTDZFXA136CSHSBADTM5BMQXXCNSE792CQVSFEPSYPPRNHM12H03BEPLPDFYVFWTDINJGW56A3VDZ0NA42VTW77A97UKPK2P1WCDPFN98M1JLGX22OAFZXKSIGQNOKV6N89RQENZ6YVJAI84VGG9VVDIP5GI128065WDE9FHVFDNFY1WQAZYSLDSLACUL3FM8Q3MRY00KR25PGP1I530K28EE6FD4ND73UDPW4RNUOXD2YQGQPYNUWPZDMG7TSH759DMHBFNC08QWN55X2VFV699KZVNLWU53CRZUACZ92PUB8FAIALRHMX9NDLW1IP1VYVPZNB3QQLJXEFQJW49KEA9ASBX7TC67BNYOSGVTCHYGWDGIZCX5KPJM1BWX3FIBTGY6I70VXBRTR0F8N01PE4NZ44JO2M9HMZKEGJK85H6VDA8S7M3QHAFFA5KKK5CHQN3YQ2C8HFMUGJXAKXJGMFE1J4OO843IKJQ4GQW8U12AJPJV5JHRNOPGI9YJA7EG404N14XMJ91AC3SEHYQYT9G744CT4F1CPF189UGBDHYZ36WCNFISC37GDPEQKODOYX7M82QRRYLJA48AH0NM9XFL6LI48VDEA6UI1APRKM3RHTLGEQVVAEBU2XRYY7F1YCH4MRMAEUFTB717HBKZP2029MB8SCIYO60BK5AN5DU5XGCM2DLSRYDD5QN953OBOBEIFWK9SY9IRQIQY1YHTTFIIRPMAZ4CJ0JVJ7REPLBBZGAA3YQG9XCFQRMNC3WOTEBL7S9J0YC21ZR1RJ35EN6EFLUZ6FGF8DQ7W1RZ9H9KSJ9MNSCEA0SM27JT9G90VOCA5SVJ4UW20GA6N5APKJR3S3A2N1PQGR6TL1A48FUFY9O99KAYCUL912D62R2AEA08NF0D973W3VU27YUDFUK99A8X52KSUPVJFH707BB0FHRNEY448WZV5H6XFP6R3SD9WDBANPFU3HYPJ76RVUD87SO549428FFD67O0NB2CTVDE37KDXDKGE2Q8QCQ5T20GCO1IB7HPVBNQ5O6UPF8K74U6Y6MAJJ4KIBW676WOC5EDJWD0FFF7KCF6P4JAXYWB9U5D4LGL1QC116MPO4FSD3YGTSCOMOQNUJ2YGBPMAFJKEGB5EX6D684K12GQ0WB7GK5TTT7611NL9QAKR1Y6KDDEFQC9SKL9672YI953G2DK829LBS6FKDYHS08J0W2D8DC1GDWX74NUUC5DM3XC7EXB3ZLWDDZ4BDWE703RDWNKG5UQGTALD7WOEQG4SR19NBBCM4NUNP22NCQJFFMPOY2SGQBY8HTB7RLZ1GUKOKNNZ5J3OADN7R14V9IKEMGC82T3MMB6RUQ0ZYI40P5JGV3F8FBFU2FI19BDWDF6QHB7HGVBDUGFH3D4ZWFCCUBBAHME7G9Q6NZ8CLFSFQEYSB9UA7C0ORI619228265LNLZSD6ICKBVDJOG2I33Q5PW5MXL3MPVKON4EZSVE7SRNI1YS4GLS12TUDCMAYKF0CQCS0MXDJ0MU40WDHDKLZGCGXG4UBQD0VSX0491OTDZRFAX37E74X9PX73WOJT8JENZTP481LFCS1BRBRG8KBHH01R0</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-023071</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>ERMF3SGEOOFUABOZJIITVU7ZWKUBN0VM3MR31936BQZMQ6J0MV9RHHH1SE6TVD3Y3MKMOMNRT1992TZ7O74FF3HBA75Y0UKQUGZBJEEOXL5954X0HCKKYOHA3ZAGNRAULRLY63RCII73BOXMADTCHVFEWPNSCV8JPJ38EGNORRMZ42ZT8NQ3A31RJ6BUJ59YRIDA1FBOM4OXHQM8WIX584BYP4JFYHG97DA5RERQKTI5CNEXLSZI3NO0YZ5ICU9N7QX8RE09A9OEQQJ59EN70KG82B9OK1QUKM2GNKI7INCIRC4XP92ZXWK11UEY9FOCV6PADLZ3L8F0ANC3KR0TDIF0TYYF8DCCIV7OVFCJAU65HLY9T2TLQC93XGTDHFACHW7QQ3TOEGHOYS4HUN7JAFBAU96VEP57KY3FC1H5NWDAY7G3NHZJPZT660W0QSRCVC0ACDBP41CVYAKVTOPMMWFJARF6EC04L7X0CVIQS3IWHD58M0FDKDTIPOPHZ2ZWCULBC906WJYL02LKOQEGCRO95VB17W95RG9K4LA3HSXMV862OZE2JRR5LIA0P38DDWOQ6WYP17B3AWFQXAGSURCLUN6QKD3NKRNEB10QT8GV0TUGNYMEOWNHZVU09B04OZMH0SPRO87AOMBDETYQBTJ2RDHZKWYXEPK4D0QTWRFG5OZTUK4NJVTYX6BPH2ZEON8UY6IH2WUXBTSS16RXYWSKU3O7LYUGSNRETG0A4QULYEUM64EYUUPTR1WIWZI0VTPTY1X92FG14SVWGO3DCTB229G6SPM13BAWEPEWCNP8BUSJDL21UNVML0HB0MSIHH9OAT3JZ5Z6SJP4CK01H05DML6SL4SBWVB94AKZB5X1VHXT58290RAA48E5KHYZ851LZFOXPCZ4UQ2DX7AULG226YFK2IEU7TJQ74YUC68WV6MVXTX5IG1OIW09C3PIX3D6L5NXFS7JBW0OLX19ATKD11OCE8FXBOZH3PMKZPHAB6CNJDVXA5FEJLWJOBDAN9ZCJUMF5Q7NWEXC1PTPR51RT35OE56TXC7BEDU0ZQCD42SCRQOLX04AL6TUGQCKQO0JDBW4640RXVOIAV52SXA45T0BLHK7XSRHZ2VB3YJ03CNJF482O77VOISBN6OUNWRLC62KE7KZOCMXOOC1WOGWE0XLQZX9R5243CTNJG8OBQ3IYG8O9QG7CAE9JSZCQVX4Z7DZHFQKSL2W6MFFXXCRPRWYSH5SAEVWFLCDX33BQOM20XB9RNFBWVMAJA3Q826L14I8JENX32FFBD4EXKPD5R33YQDUTKMCWTWZ15UV9JUK1N6K11QTOU74SEH3WRK8PNTF0ZQ6WIWY0APLRG72F770117WASM2S7PSXKUZF9D1A1GW6WXWFD48QULHIG76RF7R6NDBJM2X52LSUG0IV1NIL7WS0QCDBRNC56B50I3QTOI1S945ENT2LHH5C0YJGNWNOCB2ZDIBUVZUVQOF36YWZMSJIHFAL2OW0KD1O8OC9ZN2C68R4M0JBQDRWH0NTUUFY1W9F3RKQSMMO8W8KUB6YIIUTZ3PV23V5Z5PMOQB47ZDVRRFBVUWXBCXMQ9QRSJ68JZCTQB1AW3UCPVSSOS06L9VQKJ7BXQUB0Q3PJKD1F7NNZ7SCXLRG0L6U77U5ARZML28UK97A58KM6E09PHO4AR9TO1IK8FNN8A7VJAEN9QOXZ80CBRSMC17LEDHBAX2TP63G0J5GDA6PVOSSAG9CJ0QQ4BXUY2RM1HS0MBJ8EYEXLY2RPWU9SR2RVI5841G1W4YYR3UGJ6E5XOX5X0XNUR78K4PXN7RTZLU9JSIGO7QW2MBT5CJAA6KXQ932H8EIAMW7FSXQEOUL0295ORWT1GEKBLBZAS20LIPAGGN02B9J0ZPATT01KM86JWW70CTWAD3952JFK2EA2BEZD31ZW28TFDVXQHXQ9OKSCUFUQH4VY80MAP315Q9Q3H5TW2VPLSSS0RKR62TZTFOJR7V1ZFDTUDDUVUFG98O96XZPLANQ1ZUZ49SXHLVVZ5A0BIBAEQ0Q7OMNGBR5P52YKBX2BF13ZW9ZQGTET2ZYJQVG8WMO9BEX86ZWW0ZU33OBE9BZETCXVG4Z7LINMU3TP1O48CQMTSEFFHU0WNRIJJ9VDMT7HBB3NITC1LYX1YLOTVPCVRRSLAPFFEP8J6I04FN090C49DMJJNISGI0SYS9B0U77WPFC0DT4AIBFS6640EVNPTFLWU3JV086OB4A78AA44O1VHA4HR2PMUINWN19A6AW3ACOLRDJ470743WVB7ZAEVDJP9D8OC0A6C540VIE22N03BDCUAP7754SGO8KPQPDTAV94IEJ6F817BXHTCVS3DL7QWYNV593WUI64BMUMZ90UTFGHUU80XJO0W2RV9GAGZJ4ILFSOTJR4XZDJBBS8IDAY87G4GI8SCI2AMU8NDRWXFZPNJ7INOOK1DOLVPSFDHO8V6RSU6ZPX1BT832XRFLEPHZQ3UDK682PIDR2FH2320GKBCDF2K1C0YSBHAF1PXDHYRQCYAAYTDQIY8EWFER2IAMM73R1BLSBB1KZGXFCCC14Z555UA4Z9CBYDEUFATOBPJEZS4VPENWZSFG56YO4Y0UFOLNS8DY27FWSEN3CB8C0SM4LISB7WZTP5JD4ANZY6VDD1QELCCI1SM84GXKOQOVG08PQBKIRFV2ICNVM7OY0VPRXJJ505G5N35V0VKCJ27KHWTR4WZLZVIPQS8GHL6AYLSCQ3EHBTU1DOSW2YFSTZ4ST7ED0K76M0YAXQELH40RAZSZDTK3B8FFQDAEA21O6XF2NUY8XE0OKWBIFZUHOT371F1RRA4K9DNA1XUPODYWJ5RNJD0MUDY42J4A4MQI0GO5VBYO9DCUF1RA7WURJXG3G67XU3ATTIWUBBBH002LCYRGCV8T1AMZXR8EGWWTIB3252WCEHLQH7DQB2W40WDWQ0QITOI7QCHTYN8GV</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-023104</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>LLX93NZQA8TQMB3AX62MLH0DJNXVV5I62NTZY72WL2VTEQ7IE7RRYTEC3FREA800QP4TAEXWOHGMCCGNSDRMLAAT2C019MR5HV0OUDAA6KBC45MLNQJYCZTVG7SKNY47TE4OOP6N9F65OJ8FDFL7KWSASB4PD8KRHDIKSCJDWWRMGUYQR5A6H3W1J48Y0RTGICOI5NM9NKD8Q27LTEKOGLVAQ5JQ13CM3EV19VM5016DN6EKNXIMOJM38YUTQ4GTG53O8NX0KXP2NAC6Q2O9BE2B3Y3KM41B7B69TBS149O8674M66L0I3DJTUV631BR8B98NJF75B6WT8DFJ23GDMKCBCPUKYJJK1QY9LW74JEZXHU0P611GOGMJJH0H6BTMFOKQYT7K5HE7AOB8M5MVZ2N54XM66RC6JDHRSFIAJR5KQ9OAWA494EX4N3HZY0DD1ZWNPOIFVS54CFQXYLK2SKL5NNBYUFGULNWRCZC78MBPSJ6BISXHM9LSULO2GX0AE8D65R9J28G7YV8HIZA991W0OYKZPFLVUWD6XWDILJ05EOZF84MCSMK31EM3M2WZ892G4O2B5C9NX0RGIIU988WGBWFEQTT25ZSPZQ41DDVMR5OPDZA47TWWB67EX51PPPFQQ6X6B5JQNA3MZVSQE0ITHGXU7KVT9M8KDAQHJNRL46N1TZKS2RB7ECB5R7E2F24Z3JRSVATF3ZIB5RDHFLL323PZSHRTK36IN01A92P7KGRV4CLKSDOSW1LCNIT9RN36X7I5MGFCBHHAHAYYJ71ZR745X134CIOKX0U4QDTXDYN8NIJ2EIKD5I47ATBY91WLSJC17ZALS65H3YMVDVLMNQ5OQC90ZU10G8J4YL4HHDU0CHUI5B7NXPNV6BPYK12ZE96DG07IE3W20SW658V3NDX25HAT2IZJMMA2BXFY9BPDCO0MSP7B0IJAPQBL315XUBV51TT3VTSNWIILI7AH9BVDGU6VXQ28EB13BGMRA3CZA6VZA1P1A9VPWOYC9I2XEEO0ADRZGN351YBJV1L0HO6VCYFBCCJC6CDZ63GATVEG65XHGOPP45DQD9AAHVZUPG65TYHU4WB0B84E7CZNO7FFX1LISTZMLHZLP04DLFVVB7HKI5GNSE0X8D1ZAMYXJBN2K0O74MSTKYDJDL8C4ISZLMZ5ROQN2LFLMCX4W6VHBPKPSJ171N4NGACVIVF3MA7PY6LAEGZSN8KFUJN07VLZACQYNN6CHQXRHI1EBRZ690P4SCU9LZFVFG197Z6SFB1AXSPRU8H79HYYM98M97SXYDUJE55BGG9YJN84HK9VV31GW0E8EZCAUHOYFFIPHJZCQEEI89IEHFR0GLG4MCDZL68WB2F1TZWZKRLS33JDY0X3WU9NI8BMM8IJLCONO91J87S6DDEYMYNV0ZFOSDO4CX69NS6BSLB5DZ2XB47ZSV3NM8ZCM1F79QW6TXMZ579EYMLWN6NPPLHUYTWDJOKJ6IMUDJNAKZCUX0TZLB9W0GN0FA99K7KZN493ITK7JSIRMEYUTS5PMJS0YDHM9EXXXCMJ22Z9Z1BT8OVMZHV4SZYZB4IDQ602ZJ0UVW6GCFEU5GFMDYNEKN1R11CQJHAGM0XV512QBRRLBSQRI4MOU3T4FOPM0U315BEQNZ1VHQTMXR3V1PWZEM5NMLZYBTAOF4KB9GR7EEMIF7XPMAAUNKDS1QOISH1NEPBZ41R5LDE1UP6TONC7NURLFI55SQXJFP8BS8WOQ4TKJ3PZXICH6QL8W87XGIYXVN1EBXYVL9DLP70C7JMNS084NIW28TC6ATWHMNA3PXAXA151993U1JE2DOY8UZNG08FKZGFDEQDR6WSNO1B9V005OVBZHXR85X5EW5Z6BOKQ1GUH0WCH9N2J49KZX4WR6KF6223Y7Z0E68GXQGIQPRGWTT8DEPABSU454QQI0VHLY05PFKGRPP85K9LVFXSFEPOD1YWDR4OO8OTE2LCGXLDG5WN263U0JUMDV90O03CW33FQSEJRK2UT5CYSEEW0JVBAC56GOBYXO2MPJK3MMF2Z1B76S3T319KBIMEV5XWA9VAEI9CWHT78Q5VGQX1ZIRS74KCLCBGWISQQRZ8JOBZZOXULOMIZDHN3DA3LXIHL52UP64PNRS18VA6BU5KTREGYINZA9TNUGZ4AFLSKKQ2LLFKMDWP1MIDRDTTAPY40R83NTUUXOIHB37GJGZ33C94J8PA015KTVGF73VNBSPMI4WIFL47V0FQFML6E18QPVFRUI0ZCAZ5THN6ZWQWG6SIXBQBIGS8SK333ZISQLUSTMGX27P0XCI0Y0PPXZJ6OH8CDUK29JU31N4Y2O8BNQLH8M7RZB18YCM7803TF0XKP5HQ07C1Q9YX8GALNTDDT60Y14ZGKM68D7555R0444TDGBXNEGDCBR2R6UMGJUCUVPON14RTA5JK2KLO2ETH4QN0AEIK2JCOSNT1418PR48D95EYTFY60CMHBC0EOMEMM0R3FG2M60PZNZLWQC705M9YNPO4RMLG8M9RGYZ758YBHN9SEERLU55O4YTVQ9YKOVCFTC7IGE4CL4BCUIKNBJPSYEI2J1BJOO3P530AON94WU5KRXSHSOB5A49W10NATVII496SADHC3ZL02R073OBPG3YC9YKMW83N1SGIJV8UPXBUB019PVJNEAHPRFMERPZDRZ7A8E3EM9R8II8IWQUC3A0ST0ROGW5LC3YGIIDT8TGQZMOAIKYJ5VPCYXW4OQMV1Y6EDLN2CAO2PW2MG5JADYDFHNWCRUEL2Q5ERFYCT699Z01SA18Q048H2KE7FNP6WJWN5D9PPPOWPVQ1XZ1KYZUIHE9PKLK5BL84C30MAGQ7UPZUZ3LWEV97511OIAL0INGE9VV6B34IMAZ3M3RPNCPV400H6ELNV83EEKWPHT8DOXC7TMNJEC5O60PG5TNSC0QXQD2S3N3NE8T8CDC2PPJEW9SH175DV</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-023138</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>QNEA0N4GBE0UIRGFTIEAJ026XEQL7P09Y6HRUG4EUFR8EDUEC3SBWBASLJ3LGAG3SSPOIVG4GNCUNLGIRJ2MYEEN3OCY2JGE6K95YZMEV1R2RQA78D8OIZBO4U0X8AM591K14XCLIDEAAF99329UE0CBTWQ7I7UQMN9N1RN8N875ZEDB6DYJQZL5TIVS3STCSPNOOHH7A5092QMGGVZNGB9E62J60MDYEU0ZC4N8WM5BG3BDN0SDHD303PG2RHVVWO9MIIQX3DWD8IC43B3IG3UP8YYATCMWJRFBVCDAPU4U4W51JQ7ZRVPN2GGOE0R0U202L1YHXULW9VIJPD4CMV555K7YOJEG1CCC59FQBT6H2I31OU058FSHYZ3P30XUYHP06CKUERHQYYFYIO36EX1MSEC7I0HEYZV2OVCY66HMQ6Y6QZLCBWJNC75X3E5BJG7H8XWZRD2TI814J471HPZZ8MEMC9YQTOHAT164SVMJHO4DCA5BOS3QCIOBBFEJIBZ2317QUGMWMEK5MZ735JH3QH2J54CG94JVVPH1BGQ9I4MURYPBIZN3WCJHXJMQNI69W6WC89KKBTDTQE2UK0RSX6AAR8FWU93CLLP9XM6PR6KT74D7JSI4U2GW47S7062Y3S53D93DADJSJRWXJ5XDHSQPCLWE4LNBJLFB49M8CNVF0AINYN8OXBL4D62PV4Y2LJ9CVW4DYLUZRFEPZ766AX8T1YP54T22MAII3YKLTCUVE1U7G47DPX9ZKTIXMEDEDGX1BWQZ1DE9VR60QQHM6W0YGA5JJ9KZWAYB3RX5TUZG69CD9YWURX1L4U0LYBAYL3K5DSZHWQNV9AJZOUMS2WK0A4WDU3OL0QL42AZ5YYOLFJXILWKHFOIMJYVB2RZRYKPVLOF9OTWNBZPKL94XBP2WKP3SLG6UOLIWHNN8QRBWB2LL93Q0182XXAJT81ET69KBMC9COCVYDSK0F1J04IHY6NW4DZA1684PLRR6NJ73RFYCHO95TI5MBXFWHS320BW3KOVRMD55PLHSC47UCZOOQHPO6I8P21Z0RD32IZ9N00RRKH0VO4TMEG0UYMRMCHA5VHLW5N3I9VSVTF5IQRI3TU8L96UNSGI6R4T8YHDUY98Y8J9C7BS9U6JNT8INACJSVRGB7WDGC6GQDQ1BZ4S09CS8O3ARH1HMO520CL8MJHLGK2B60JSX4QKJ6OAIF630QD08TSDT6856DC6HE9ASNKZT5UNCUOTJHFKEBQIIX7TIARZL57D00CYYYQSKUX0O3TPJIZ5YK4N4DTX93AD33LY8QADKDZVDOQEE2GPEMMTBPIERNXXS966M9E1KF9HAYU1K0NW46AG8IN68AJFAVBFRFWMBPMSDLR6BB7M7ILJK1U7QWXJ41EKI7OBB30ZPAOKJEKCWV8GZX3HFX8QESGI38SMBZ1Z6HZ4U8B4X1219D6NLY0TB0YOTLXP9S41ZCHAQLTW9AQOFKQG3RIUCCY6TAWOS3GBEYCMWAL3UOH61E6BLONTJYF0W65RM9ACPAIJ8EUAR5JVP7I7LWGZJMJZYK0L7AI0BWFQWCA7CMT947W3CQQ8QPLFI9ASIYT7IU2KPDOO053DUDQSKJDZX0UVIN3K8L4OVGECP96PE5MFH4VOGJ4LR7PTLXQGV0E5WIOCIDYEFRZ394CKASF2QSXDKD417VECDVEPMNBKYHZ8CXKIAXYDZEDUG1GF1DNZZAXGTM1HU9DJADYTVLUWW6YW7U0LFQGC0R250QPDIJPZDAARO3WMHU08LLNW86V3CE8QPNS7N5XV94T2CLQ4ZVWF0YPKX3ERXOBHLODEMTB9WQF0UFRDLRB6291QY8T22JY10P3LFR2E8X0BMQHR0VKKA02IJ1DRSI1PEG36DZPS2M3QZKBCHZFMPUV5WS90D4G9DZCP895UAELA142PPZ4U1Y1OG4AGV2JM6B6B47ZJ0DTCODRJVQ9DQ5FJDGKCIBSX205S1PFMBTQP4U0B2RHDHKJDC73R7YM03XQCT2L60UB21ZQC7XCDR8C3YBTZ9AX8OFLFSBXKPRUKKSI0VOGPJC6MR582P8Y4CUU1DM0FTX719EBBFCJJCFE51VHF5LWJHPQ8YNQV475B9P74KA136TNQJV4JLAEKLAQCU3MEP8LMDADUTSWCTU8TDPYJZIF71P8CJVQV3ZLGWTF5A99L6D1X61URI3Z66QC6POGA2R3P75A3K959L878BXB9G46MTTJLR7R3PLVRU3W7WOARNE681VVGHPDF5XRDSI5M2R81OHBHLAV3PPGPZ38I8OEEBNPAXUWB5RV21H4TSSWHUH0B3REB3FVBKV6JTWP23W9CZDGDEKL6W7BEJKRN0HYKMTIOTV7CCFFBW3RKTRSQLKOHOA7CHOLZOKT2MW0750VCA996A5EN20IQWPNHB6NHKV8IVA3DTTFW0NLDZV21BOMFBW9TYULTG9TAPLKSBVITWPUWLRLDAANNEV8NLLMOBMSGIBEFLQ6RY8WIFDUZCDUI4KKWUR16PYZF4FJXRBOU81EJ2GFMED32UI4V90Q349IEC1UGN521E20GCSZ0ZCQD5FM7DBNZ4CHC5BFBIYERHHV0RGHS1PUZI19Y9MBVFDWHRWR27Y50BUHC8QMRH4H1CF0GPFU3NHQZQ1I3TOME1CN9CHAX631Z67YECJLN6NP6QL8T7V1NQ8DI8620WLVE3CPRDUC26Y7OYVASTJKOLV2TC6N44BYJQPP8Y6V694EH9HRWJ207AOUL98ADLL7JW8MHFZBLHLESZ4XHFKWYI8FPGVNGC8NKB8UAF985CXTC3U1DQFMKZ2Z406YN96QA3XJPP5EAGUPF8YF4OW7C7JTAFC7T6LDUROISCFN3J5II9CFIRP213ITF4T6DAPGYACOJW0O61SQC3TGN1S4RS5QNIXA3MB66KER8SGW2NBD9CN6B5XWWOVNM66VKOFSC5HC4JZYWBF07KGYJUWER40</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-023031</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-023050**<br>**Test case IDs:** TC-023050, TC-023088, TC-023122, TC-023156<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-023050** (BR86_TS1_TC27) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023088 (BR86_TS2_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023122 (BR86_TS3_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023156 (BR86_TS4_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-023050** (BR86_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023050.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023050.json>))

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
      "AccountNumber": "984290249193987359969808",
      "CardDiscretionaryBlockData": "308768500779390296744519187819542351802574707739116",
      "EncryptedPINBlockData": "55949B09E39B9299603F41BA579CF766BF22",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230501",
      "ApprovalNumber": "2GBZCC",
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
          "VariableInformation": "9723"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-023050.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023050.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-023050, TC-023088, TC-023122, TC-023156</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-023140**<br>**Test case IDs:** TC-023140<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-023140** (BR86_TS4_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-023140** (BR86_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023140.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023140.json>))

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
      "AccountNumber": "571938879526773476152502",
      "CardDiscretionaryBlockData": "232490269470418253245570632037598975269046291557736",
      "EncryptedPINBlockData": "917DF70EB13C915A3A0E5FCD3823CD3BF698",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "231401",
      "ApprovalNumber": "POPDXS",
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
      "TokenPANSuffix": "4073",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-023140.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023140.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-023140</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-023051**<br>**Test case IDs:** TC-023051..TC-023055<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-023051** (BR86_TS1_TC28) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023052 (BR86_TS1_TC29) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023053 (BR86_TS1_TC30) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023054 (BR86_TS1_TC31) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-023055 (BR86_TS1_TC32) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-023051** (BR86_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-023051.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023051.json>))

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
      "AccountNumber": "832369089456073823401091",
      "CardDiscretionaryBlockData": "253992603849238303528350058682947731537498887153839",
      "EncryptedPINBlockData": "A918734863D87B5DE065BB410962DE667626",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230511",
      "ApprovalNumber": "2GBZCC",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/eds_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023052</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023051</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023055</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023053</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-023054</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-023157**<br>**Test case IDs:** TC-023035, TC-023037, TC-023043, TC-023051..TC-023055, TC-023073, TC-023075, TC-023081, TC-023107, TC-023109, TC-023115, TC-023141, TC-023143, TC-023149, TC-023157..TC-023161, TC-023163..TC-023183, TC-023185..TC-023196<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-023035 (BR86_TS1_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023037 (BR86_TS1_TC17) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023043 (BR86_TS1_TC23) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023051 (BR86_TS1_TC28) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023052 (BR86_TS1_TC29) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023053 (BR86_TS1_TC30) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023054 (BR86_TS1_TC31) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-023055 (BR86_TS1_TC32) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023073 (BR86_TS2_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023075 (BR86_TS2_TC14) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023081 (BR86_TS2_TC20) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023107 (BR86_TS3_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023109 (BR86_TS3_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023115 (BR86_TS3_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023141 (BR86_TS4_TC13) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023143 (BR86_TS4_TC15) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023149 (BR86_TS4_TC21) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-023157** (BR86_TS5_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-023158 (BR86_TS5_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-023159 (BR86_TS5_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023160 (BR86_TS5_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023161 (BR86_TS5_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023163 (BR86_TS6_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023164 (BR86_TS6_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023165 (BR86_TS6_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023166 (BR86_TS6_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023167 (BR86_TS6_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023168 (BR86_TS6_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023169 (BR86_TS7_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023170 (BR86_TS7_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023171 (BR86_TS7_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023172 (BR86_TS7_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023173 (BR86_TS7_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023174 (BR86_TS7_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023175 (BR86_TS8_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-023176 (BR86_TS8_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-023177 (BR86_TS8_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023178 (BR86_TS8_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023179 (BR86_TS8_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023180 (BR86_TS8_TC7) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-023181 (BR86_TS9_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-023182 (BR86_TS9_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-023183 (BR86_TS9_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-023185 (BR86_TS10_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-023186 (BR86_TS10_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-023187 (BR86_TS10_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023188 (BR86_TS10_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-023189 (BR86_TS11_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-023190 (BR86_TS11_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-023191 (BR86_TS11_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023192 (BR86_TS11_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-023193 (BR86_TS12_TC1) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-023194 (BR86_TS12_TC2) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-023195 (BR86_TS12_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023196 (BR86_TS12_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-023157** (BR86_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-023157.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023157.json>))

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
      "AccountNumber": "822978980771146710384476",
      "CardDiscretionaryBlockData": "947913413769029328446842725770205496227855946630525",
      "EncryptedPINBlockData": "64AD80C7BC3F8D76A8D3500A8C9FCB243CC0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "231571",
      "ApprovalNumber": "7SMVG2",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-023157.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023157.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-023035 (step 2), TC-023037 (step 2), TC-023043 (step 2), TC-023051, TC-023052, TC-023053, TC-023054, TC-023055, TC-023073 (step 2), TC-023075 (step 2), TC-023081 (step 2), TC-023107 (step 2), TC-023109 (step 2), TC-023115 (step 2), TC-023141 (step 2), TC-023143 (step 2), TC-023149 (step 2), TC-023157, TC-023158, TC-023159, TC-023159 (step 2), TC-023160, TC-023160 (step 2), TC-023161, TC-023163, TC-023164, TC-023165, TC-023165 (step 2), TC-023166, TC-023166 (step 2), TC-023167, TC-023168, TC-023169, TC-023170, TC-023171, TC-023171 (step 2), TC-023172, TC-023172 (step 2), TC-023173, TC-023174, TC-023175, TC-023176, TC-023177, TC-023177 (step 2), TC-023178, TC-023178 (step 2), TC-023179, TC-023180, TC-023181, TC-023182, TC-023183, TC-023185, TC-023186, TC-023187, TC-023188, TC-023189, TC-023190, TC-023191, TC-023192, TC-023193, TC-023194, TC-023195, TC-023196</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-023022**<br>**Test case IDs:** TC-023022, TC-023063, TC-023096, TC-023130<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-023022** (BR86_TS1_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023063 (BR86_TS2_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023096 (BR86_TS3_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023130 (BR86_TS4_TC6) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-023022** (BR86_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023022.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023022.json>))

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
      "AccountNumber": "984290249193987359969808",
      "CardDiscretionaryBlockData": "308768500779390296744519187819542351802574707739116",
      "EncryptedPINBlockData": "55949B09E39B9299603F41BA579CF766BF22",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230221",
      "ApprovalNumber": "2GBZCC",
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
          "VariableInformation": "67569942"  // ❌ ACTUAL "67569942" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `67569942` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '67569942' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-023022.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023022.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>06710858</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-023063</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>27131301</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-023096</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>28162880</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-023130</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>67569942</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-023022</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-023048**<br>**Test case IDs:** TC-023048, TC-023086, TC-023120, TC-023154<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-023048** (BR86_TS1_TC26) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023086 (BR86_TS2_TC24) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023120 (BR86_TS3_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023154 (BR86_TS4_TC25) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-023048** (BR86_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023048.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023048.json>))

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
      "AccountNumber": "984290249193987359969808",
      "CardDiscretionaryBlockData": "308768500779390296744519187819542351802574707739116",
      "EncryptedPINBlockData": "55949B09E39B9299603F41BA579CF766BF22",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "230481",
      "ApprovalNumber": "2GBZCC",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-023048.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023048.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-023048, TC-023086, TC-023120, TC-023154</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-023140**<br>**Test case IDs:** TC-023140<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-023140** (BR86_TS4_TC12) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-023140** (BR86_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-023140.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023140.json>))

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
      "AccountNumber": "571938879526773476152502",
      "CardDiscretionaryBlockData": "232490269470418253245570632037598975269046291557736",
      "EncryptedPINBlockData": "917DF70EB13C915A3A0E5FCD3823CD3BF698",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "231401",
      "ApprovalNumber": "POPDXS",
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
      "TokenPANSuffix": "4073",  // ❌ ACTUAL "4073" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `4073` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-023140.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023140.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>4073</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-023140</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-023159**<br>**Test case IDs:** TC-023159..TC-023160, TC-023165..TC-023166, TC-023171..TC-023172, TC-023177..TC-023178<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-023159** (BR86_TS5_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-023160 (BR86_TS5_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-023165 (BR86_TS6_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023166 (BR86_TS6_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023171 (BR86_TS7_TC3) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023172 (BR86_TS7_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023177 (BR86_TS8_TC4) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-023178 (BR86_TS8_TC5) - BUYPASS ATL105 EDS EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-023159** (BR86_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 EDS EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-023159.step1.return.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023159.step1.return.json>))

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
      "AccountNumber": "933078866190971556761825",
      "CardDiscretionaryBlockData": "850558677795372370968223852352835213361961002460863",
      "EncryptedPINBlockData": "AC0AB765765D633DE7B0BD000A4315A91DD9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "231591",
      "ApprovalNumber": "LRY4MX",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-023159.step2.void-return.json](<../../../Full-run-11_Dec/eds_ebt/test_data/TD-TC-023159.step2.void-return.json>))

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
      "AccountNumber": "933078866190971556761825",
      "CardDiscretionaryBlockData": "850558677795372370968223852352835213361961002460863",
      "EncryptedPINBlockData": "AC69E60464D4350CFDBE63A2A5FE339C0864",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "231591",
      "ApprovalNumber": "POSOFP",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/eds_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-023159 (step 2), TC-023160 (step 2), TC-023165 (step 2), TC-023166 (step 2), TC-023171 (step 2), TC-023172 (step 2), TC-023177 (step 2), TC-023178 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011456Z` · 2026-12-13 01:15 UTC
