# Full-run-11_Dec - kentucky_ebt (BR81 BUYPASS ATL105 Kentucky EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/kentucky_ebt](<../../../Full-run-11_Dec/kentucky_ebt>) - BR `kentucky_ebt` (BR81 BUYPASS ATL105 Kentucky EBT, build `full-atl105-8f06197896`), validated only from this run's own files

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
<tr><td>10</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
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

**183 test cases · 295 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183<br>**Example:** **TC-021851**<br>**Test case IDs:** TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916..TC-021917, TC-021919..TC-021921, TC-021923..TC-021924, TC-021928..TC-021942, TC-021944..TC-021945, TC-021947..TC-021948, TC-021950..TC-021952, TC-021954..TC-021955, TC-021959..TC-021972, TC-021974..TC-021975, TC-021977..TC-021990, TC-021992..TC-022037, TC-022039..TC-022055, TC-022057..TC-022065<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-021851** (BR81_TS1_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021853 (BR81_TS1_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021854 (BR81_TS1_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021855 (BR81_TS1_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021857 (BR81_TS1_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021858 (BR81_TS1_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021862 (BR81_TS1_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021863 (BR81_TS1_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021864 (BR81_TS1_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021865 (BR81_TS1_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021866 (BR81_TS1_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021867 (BR81_TS1_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021868 (BR81_TS1_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021869 (BR81_TS1_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021870 (BR81_TS1_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021871 (BR81_TS1_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021872 (BR81_TS1_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021873 (BR81_TS1_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021874 (BR81_TS1_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021875 (BR81_TS1_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021876 (BR81_TS1_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021877 (BR81_TS1_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021878 (BR81_TS1_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021881 (BR81_TS1_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021883 (BR81_TS1_TC25) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021884 (BR81_TS1_TC26) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021885 (BR81_TS1_TC27) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021886 (BR81_TS1_TC28) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021887 (BR81_TS2_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021889 (BR81_TS2_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021890 (BR81_TS2_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021891 (BR81_TS2_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021893 (BR81_TS2_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021894 (BR81_TS2_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021898 (BR81_TS2_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021899 (BR81_TS2_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021900 (BR81_TS2_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021901 (BR81_TS2_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021902 (BR81_TS2_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021903 (BR81_TS2_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021904 (BR81_TS2_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021905 (BR81_TS2_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021906 (BR81_TS2_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021907 (BR81_TS2_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021908 (BR81_TS2_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021909 (BR81_TS2_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021910 (BR81_TS2_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021911 (BR81_TS2_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021913 (BR81_TS2_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021914 (BR81_TS2_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021916 (BR81_TS2_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021917 (BR81_TS3_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021919 (BR81_TS3_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021920 (BR81_TS3_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021921 (BR81_TS3_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021923 (BR81_TS3_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021924 (BR81_TS3_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021928 (BR81_TS3_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021929 (BR81_TS3_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021930 (BR81_TS3_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021931 (BR81_TS3_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021932 (BR81_TS3_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021933 (BR81_TS3_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021934 (BR81_TS3_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021935 (BR81_TS3_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021936 (BR81_TS3_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021937 (BR81_TS3_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021938 (BR81_TS3_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021939 (BR81_TS3_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021940 (BR81_TS3_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021941 (BR81_TS3_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021942 (BR81_TS3_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021944 (BR81_TS3_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021945 (BR81_TS3_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021947 (BR81_TS3_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021948 (BR81_TS4_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021950 (BR81_TS4_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021951 (BR81_TS4_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021952 (BR81_TS4_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021954 (BR81_TS4_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021955 (BR81_TS4_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021959 (BR81_TS4_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021960 (BR81_TS4_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021961 (BR81_TS4_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021962 (BR81_TS4_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021963 (BR81_TS4_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021964 (BR81_TS4_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021965 (BR81_TS4_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021966 (BR81_TS4_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021967 (BR81_TS4_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021968 (BR81_TS4_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021969 (BR81_TS4_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021970 (BR81_TS4_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021971 (BR81_TS4_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021972 (BR81_TS4_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021974 (BR81_TS4_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021975 (BR81_TS4_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021977 (BR81_TS4_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021978 (BR81_TS5_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021979 (BR81_TS5_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021980 (BR81_TS5_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021981 (BR81_TS5_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021982 (BR81_TS5_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021983 (BR81_TS5_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021984 (BR81_TS5_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021985 (BR81_TS5_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021986 (BR81_TS5_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021987 (BR81_TS5_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021988 (BR81_TS5_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021989 (BR81_TS5_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021990 (BR81_TS5_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021992 (BR81_TS6_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021993 (BR81_TS6_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021994 (BR81_TS6_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021995 (BR81_TS6_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021996 (BR81_TS6_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021997 (BR81_TS6_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021998 (BR81_TS6_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021999 (BR81_TS6_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022000 (BR81_TS6_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022001 (BR81_TS6_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022002 (BR81_TS6_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022003 (BR81_TS6_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022004 (BR81_TS6_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022005 (BR81_TS6_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022006 (BR81_TS7_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-022007 (BR81_TS7_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022008 (BR81_TS7_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022009 (BR81_TS7_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022010 (BR81_TS7_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022011 (BR81_TS7_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022012 (BR81_TS7_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022013 (BR81_TS7_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022014 (BR81_TS7_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022015 (BR81_TS7_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022016 (BR81_TS7_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022017 (BR81_TS7_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022018 (BR81_TS7_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022019 (BR81_TS7_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022020 (BR81_TS8_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-022021 (BR81_TS8_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022022 (BR81_TS8_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022023 (BR81_TS8_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022024 (BR81_TS8_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022025 (BR81_TS8_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022026 (BR81_TS8_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022027 (BR81_TS8_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022028 (BR81_TS8_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022029 (BR81_TS8_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022030 (BR81_TS8_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022031 (BR81_TS8_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022032 (BR81_TS8_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022033 (BR81_TS8_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022034 (BR81_TS9_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022035 (BR81_TS9_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022036 (BR81_TS9_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022037 (BR81_TS9_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022039 (BR81_TS10_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022040 (BR81_TS10_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022041 (BR81_TS10_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022042 (BR81_TS10_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022043 (BR81_TS10_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022044 (BR81_TS11_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022045 (BR81_TS11_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022046 (BR81_TS11_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022047 (BR81_TS11_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022048 (BR81_TS11_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022049 (BR81_TS12_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022050 (BR81_TS12_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022051 (BR81_TS12_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022052 (BR81_TS12_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022053 (BR81_TS12_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022054 (BR81_TS13_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-022055 (BR81_TS13_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022057 (BR81_TS14_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-022058 (BR81_TS14_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022059 (BR81_TS14_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-022060 (BR81_TS15_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-022061 (BR81_TS15_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022062 (BR81_TS15_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-022063 (BR81_TS16_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-022064 (BR81_TS16_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022065 (BR81_TS16_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-021851** (BR81_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>))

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
      "AccountNumber": "908396107599073867130342",
      "CardDiscretionaryBlockData": "331690546226555873495299521343605048445886007048853",
      "EncryptedPINBlockData": "C233D08C4802EA86FA1274BF0CC344535E34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218511",
      "ApprovalNumber": "K3HTEO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3856872342",
      "JobNumber": "7126782483",
      "DriverIdentificationNumber": "6750607043",
      "FleetEmployeeNumber": "2440060693",
      "License": "8989027902",
      "JobID": "004866527775",
      "Department": "762247472698",
      "CustomerData": "270461786437",
      "UserID": "933479308517",
      "VehicleID": "69254797",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 295 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-021936 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>3</td><td>TC-022060, TC-022061, TC-022062</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-021934 (step 2), TC-021935 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>68</td><td>TC-021917, TC-021919, TC-021920, TC-021921, TC-021923, TC-021924, TC-021928, TC-021929, TC-021930, TC-021931, TC-021932, TC-021932 (step 2), TC-021933, TC-021933 (step 2), TC-021934, TC-021935, TC-021936, TC-021937, TC-021937 (step 2), TC-021937 (step 3), TC-021938, TC-021938 (step 2), TC-021939, TC-021939 (step 2), TC-021939 (step 3), TC-021939 (step 4), TC-021940, TC-021940 (step 2), TC-021941, TC-021941 (step 2), TC-021942, TC-021944, TC-021945, TC-021947, TC-022006, TC-022007, TC-022008, TC-022008 (step 2), TC-022009, TC-022009 (step 2), TC-022010, TC-022010 (step 2), TC-022010 (step 3), TC-022011, TC-022011 (step 2), TC-022011 (step 3), TC-022012, TC-022012 (step 2), TC-022013, TC-022013 (step 2), TC-022014, TC-022014 (step 2), TC-022014 (step 3), TC-022015, TC-022015 (step 2), TC-022016, TC-022016 (step 2), TC-022017, TC-022018, TC-022018 (step 2), TC-022019, TC-022044, TC-022045, TC-022045 (step 2), TC-022046, TC-022046 (step 2), TC-022047, TC-022048</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-021872 (step 2), TC-021905 (step 2), TC-021966 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>8</td><td>TC-022054, TC-022055, TC-022057, TC-022058, TC-022059, TC-022063, TC-022064, TC-022065</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-021870 (step 2), TC-021871 (step 2), TC-021903 (step 2), TC-021904 (step 2), TC-021964 (step 2), TC-021965 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>204</td><td>TC-021851, TC-021853, TC-021854, TC-021855, TC-021857, TC-021858, TC-021862, TC-021863, TC-021864, TC-021865, TC-021866, TC-021867, TC-021868, TC-021868 (step 2), TC-021869, TC-021869 (step 2), TC-021870, TC-021871, TC-021872, TC-021873, TC-021873 (step 2), TC-021873 (step 3), TC-021874, TC-021874 (step 2), TC-021875, TC-021875 (step 2), TC-021875 (step 3), TC-021875 (step 4), TC-021876, TC-021876 (step 2), TC-021877, TC-021877 (step 2), TC-021878, TC-021881, TC-021883, TC-021884, TC-021885, TC-021886, TC-021887, TC-021889, TC-021890, TC-021891, TC-021893, TC-021894, TC-021898, TC-021899, TC-021900, TC-021901, TC-021901 (step 2), TC-021902, TC-021902 (step 2), TC-021903, TC-021904, TC-021905, TC-021906, TC-021906 (step 2), TC-021906 (step 3), TC-021907, TC-021907 (step 2), TC-021908, TC-021908 (step 2), TC-021908 (step 3), TC-021908 (step 4), TC-021909, TC-021909 (step 2), TC-021910, TC-021910 (step 2), TC-021911, TC-021913, TC-021914, TC-021916, TC-021948, TC-021950, TC-021951, TC-021952, TC-021954, TC-021955, TC-021959, TC-021960, TC-021961, TC-021962, TC-021962 (step 2), TC-021963, TC-021963 (step 2), TC-021964, TC-021965, TC-021966, TC-021967, TC-021967 (step 2), TC-021967 (step 3), TC-021968, TC-021968 (step 2), TC-021969, TC-021969 (step 2), TC-021969 (step 3), TC-021969 (step 4), TC-021970, TC-021970 (step 2), TC-021971, TC-021971 (step 2), TC-021972, TC-021974, TC-021975, TC-021977, TC-021978, TC-021979, TC-021980, TC-021980 (step 2), TC-021981, TC-021981 (step 2), TC-021982, TC-021982 (step 2), TC-021982 (step 3), TC-021983, TC-021983 (step 2), TC-021983 (step 3), TC-021984, TC-021984 (step 2), TC-021985, TC-021985 (step 2), TC-021986, TC-021986 (step 2), TC-021986 (step 3), TC-021987, TC-021987 (step 2), TC-021988, TC-021988 (step 2), TC-021989, TC-021990, TC-021990 (step 2), TC-021992, TC-021993, TC-021994, TC-021994 (step 2), TC-021995, TC-021995 (step 2), TC-021996, TC-021996 (step 2), TC-021996 (step 3), TC-021997, TC-021997 (step 2), TC-021997 (step 3), TC-021998, TC-021998 (step 2), TC-021999, TC-021999 (step 2), TC-022000, TC-022000 (step 2), TC-022000 (step 3), TC-022001, TC-022001 (step 2), TC-022002, TC-022002 (step 2), TC-022003, TC-022004, TC-022004 (step 2), TC-022005, TC-022020, TC-022021, TC-022022, TC-022022 (step 2), TC-022023, TC-022023 (step 2), TC-022024, TC-022024 (step 2), TC-022024 (step 3), TC-022025, TC-022025 (step 2), TC-022025 (step 3), TC-022026, TC-022026 (step 2), TC-022027, TC-022027 (step 2), TC-022028, TC-022028 (step 2), TC-022028 (step 3), TC-022029, TC-022029 (step 2), TC-022030, TC-022030 (step 2), TC-022031, TC-022032, TC-022032 (step 2), TC-022033, TC-022034, TC-022035, TC-022035 (step 2), TC-022036, TC-022036 (step 2), TC-022037, TC-022039, TC-022040, TC-022040 (step 2), TC-022041, TC-022041 (step 2), TC-022042, TC-022043, TC-022049, TC-022050, TC-022050 (step 2), TC-022051, TC-022051 (step 2), TC-022052, TC-022053</td></tr></tbody></table>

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

**92 test cases · 148 test data files** (83 positive / 9 negative)<br>**DEV status of these test cases:** `pending_sme` 92 · `needs_client_input` 92 · `requires_review` 92 · `blocked_verification` 92<br>**Example:** **TC-021851**<br>**Test case IDs:** TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916, TC-021978..TC-021990, TC-021992..TC-022005, TC-022034..TC-022037, TC-022039..TC-022043, TC-022054..TC-022055, TC-022057..TC-022059<br>

<details><summary>All 92 test cases (ID - name)</summary>

• **TC-021851** (BR81_TS1_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021853 (BR81_TS1_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021854 (BR81_TS1_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021855 (BR81_TS1_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021857 (BR81_TS1_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021858 (BR81_TS1_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021862 (BR81_TS1_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021863 (BR81_TS1_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021864 (BR81_TS1_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021865 (BR81_TS1_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021866 (BR81_TS1_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021867 (BR81_TS1_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021868 (BR81_TS1_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021869 (BR81_TS1_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021870 (BR81_TS1_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021871 (BR81_TS1_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021872 (BR81_TS1_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021873 (BR81_TS1_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021874 (BR81_TS1_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021875 (BR81_TS1_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021876 (BR81_TS1_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021877 (BR81_TS1_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021878 (BR81_TS1_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021881 (BR81_TS1_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021883 (BR81_TS1_TC25) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021884 (BR81_TS1_TC26) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021885 (BR81_TS1_TC27) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021886 (BR81_TS1_TC28) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021887 (BR81_TS2_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021889 (BR81_TS2_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021890 (BR81_TS2_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021891 (BR81_TS2_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021893 (BR81_TS2_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021894 (BR81_TS2_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021898 (BR81_TS2_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021899 (BR81_TS2_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021900 (BR81_TS2_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021901 (BR81_TS2_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021902 (BR81_TS2_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021903 (BR81_TS2_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021904 (BR81_TS2_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021905 (BR81_TS2_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021906 (BR81_TS2_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021907 (BR81_TS2_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021908 (BR81_TS2_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021909 (BR81_TS2_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021910 (BR81_TS2_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021911 (BR81_TS2_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021913 (BR81_TS2_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021914 (BR81_TS2_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021916 (BR81_TS2_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021978 (BR81_TS5_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021979 (BR81_TS5_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021980 (BR81_TS5_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021981 (BR81_TS5_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021982 (BR81_TS5_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021983 (BR81_TS5_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021984 (BR81_TS5_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021985 (BR81_TS5_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021986 (BR81_TS5_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021987 (BR81_TS5_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021988 (BR81_TS5_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021989 (BR81_TS5_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021990 (BR81_TS5_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021992 (BR81_TS6_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021993 (BR81_TS6_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021994 (BR81_TS6_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021995 (BR81_TS6_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021996 (BR81_TS6_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021997 (BR81_TS6_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021998 (BR81_TS6_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021999 (BR81_TS6_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022000 (BR81_TS6_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022001 (BR81_TS6_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022002 (BR81_TS6_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022003 (BR81_TS6_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022004 (BR81_TS6_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022005 (BR81_TS6_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022034 (BR81_TS9_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022035 (BR81_TS9_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022036 (BR81_TS9_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022037 (BR81_TS9_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022039 (BR81_TS10_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022040 (BR81_TS10_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022041 (BR81_TS10_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022042 (BR81_TS10_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022043 (BR81_TS10_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022054 (BR81_TS13_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-022055 (BR81_TS13_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022057 (BR81_TS14_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-022058 (BR81_TS14_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022059 (BR81_TS14_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-021851** (BR81_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>))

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
      "AccountNumber": "908396107599073867130342",
      "CardDiscretionaryBlockData": "331690546226555873495299521343605048445886007048853",  // ❌ ACTUAL "331690546226555873495299521343605048445886007048853" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "C233D08C4802EA86FA1274BF0CC344535E34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218511",
      "ApprovalNumber": "K3HTEO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3856872342",
      "JobNumber": "7126782483",
      "DriverIdentificationNumber": "6750607043",
      "FleetEmployeeNumber": "2440060693",
      "License": "8989027902",
      "JobID": "004866527775",
      "Department": "762247472698",
      "CustomerData": "270461786437",
      "UserID": "933479308517",
      "VehicleID": "69254797",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `331690546226555873495299521343605048445886007048853` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 148 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>024373011057871809199097784623747843164850670520708</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021996, TC-021996 (step 2), TC-021996 (step 3)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>027991616645365739738523573098346473375098527104414</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022042</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>052718678845199722245934219577519347449358216059585</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021980, TC-021980 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>063636841867360476402695946619542818049545785764261</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021884</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>069654719683182313241941058432289801518091588684484</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021981, TC-021981 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>075671935088358928101761182546159562413601480558951</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-021908, TC-021908 (step 2), TC-021908 (step 3), TC-021908 (step 4)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>078458934384477267060982064286243242628706606163812</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022035, TC-022035 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>082714458157836882235913033936870848943154820287766</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022040, TC-022040 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>084790247183352922052293654030534706021320010215678</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021902, TC-021902 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>109917241407365541311192836926687306854830220887328</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021874, TC-021874 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>116685733215013480323479772332283259985641688543684</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021901, TC-021901 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>151107846236491975358458157992118780924891412074537</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021909, TC-021909 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>159796356542920643100222952013096446209289808171096</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021911</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>161329829510635546702271687876651585072725612901090</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021982, TC-021982 (step 2), TC-021982 (step 3)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>169595751407136086093827255355261487310507929713701</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021877, TC-021877 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>171698855496421889849972874321428124414795095464128</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022034</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>181686809295769584563709439297119341680346276401189</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021903, TC-021903 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>197298279090431943037940212707518174705425996789347</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021992, TC-021993, TC-022005</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>205926672705903660873776393632332936922247970357051</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022002, TC-022002 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>217584966672254510179949238815615001759085720848291</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021997, TC-021997 (step 2), TC-021997 (step 3)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>246022715740215541182023516768462328555708146319908</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-021887, TC-021889, TC-021890, TC-021891, TC-021893, TC-021894, TC-021898, TC-021899, TC-021900, TC-021913, TC-021914, TC-021916</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>259519113815624824316084090505909332629984337330867</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021872 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>279198282558873432993052268976728217591700517796677</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022001, TC-022001 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>310589529002907165798848416946125647570684143019800</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021989</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>331690546226555873495299521343605048445886007048853</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-021851, TC-021853, TC-021854, TC-021855, TC-021857, TC-021858, TC-021862, TC-021863, TC-021864, TC-021865, TC-021866, TC-021867, TC-021881, TC-021883</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>337023602302811815302864965730422621002966256626228</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022039, TC-022043</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>348811868766405774202191283041890889870919606464423</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021906, TC-021906 (step 2), TC-021906 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>349017461852808639631328851169687553152328883659376</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021872</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>355070301084027261127131816344943771430370501628282</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021907, TC-021907 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>434578147841681305649277860122226975269657979402916</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-022000, TC-022000 (step 2), TC-022000 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>459215344760266203851245726150172112491895982779420</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022036, TC-022036 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>478453550909825165546737810814815459933556579246840</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022004, TC-022004 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>485490549917758156324259692297165515724258370101107</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021878</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>486354608541379714909417911165044533933554867578184</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021885</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>514138848772268984506267925658313764337166072139547</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021873, TC-021873 (step 2), TC-021873 (step 3)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>515751904044007756108595622617431363208782225201914</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-021875, TC-021875 (step 2), TC-021875 (step 3), TC-021875 (step 4)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>534887789672717589330528824829085266131751702882663</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021987, TC-021987 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>542245473967931301805035040783496900990271634068055</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021905 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>549512724773442035465602584793864614014679022427539</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021995, TC-021995 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>554709728188566266300483311216527108467052290483674</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022041, TC-022041 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>555376428514849284382433418147740407395280717458575</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022058</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>586519255834979992139252486693165074946997509623310</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021870, TC-021870 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>590000577949908946724276895036029615871794384322735</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021868, TC-021868 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>602183606886662374843560277747332261190689299277857</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021910, TC-021910 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>607432439596590589909390889806582171855023583001631</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021876, TC-021876 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>620542810931899309822154807504718706164435374998322</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021886</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>655097702747595300535965320472956441512693081741351</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021978, TC-021979</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>710658637093625144057538388274633295729326889799105</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021994, TC-021994 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>745382781858364713027907323004086160783859067939756</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021999, TC-021999 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>774417955456349342778403702543160934678567051099183</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021904, TC-021904 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>798068934952518085110530653162405846681150424889208</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021983, TC-021983 (step 2), TC-021983 (step 3)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>804008123136729014512591162119562947559343795356762</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021984, TC-021984 (step 2)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>807843317848887921459029898990613586620043715566313</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021869, TC-021869 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>821297547946111464267304310954890739889501743794534</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021871, TC-021871 (step 2)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>833139717364798315983960724138358918146342990623844</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021988, TC-021988 (step 2)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>856843220366329254098367193861105922642209278978277</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022003</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>859234852052330099141176497631847792401384666739986</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022054</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>863263724587054815559878685211108921081501883449857</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021985, TC-021985 (step 2)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>866523705293270142982654020356373129714635635509370</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021990, TC-021990 (step 2)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>875433678139276323719540789271752099168260263014380</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-022057, TC-022059</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>898538368486847762214861793069753954640353220229624</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022055</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>916796096535727410284469885949291478382554307847841</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021986, TC-021986 (step 2), TC-021986 (step 3)</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>927856950713336296891880641746955238656849070124261</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021905</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>966847801713382994229974682959104730597742954410068</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021998, TC-021998 (step 2)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>977747117524176983995395375841805450549754157753226</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-022037</td></tr></tbody></table>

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

**96 test cases · 100 test data files** (92 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 96 · `needs_client_input` 96 · `requires_review` 96 · `blocked_verification` 96<br>**Example:** **TC-021851**<br>**Test case IDs:** TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021884, TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916..TC-021917, TC-021919..TC-021921, TC-021923..TC-021924, TC-021928..TC-021942, TC-021944..TC-021945, TC-021947..TC-021948, TC-021950..TC-021952, TC-021954..TC-021955, TC-021959..TC-021972, TC-021974..TC-021975, TC-021977<br>

<details><summary>All 96 test cases (ID - name)</summary>

• **TC-021851** (BR81_TS1_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021853 (BR81_TS1_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021854 (BR81_TS1_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021855 (BR81_TS1_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021857 (BR81_TS1_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021858 (BR81_TS1_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021862 (BR81_TS1_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021863 (BR81_TS1_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021864 (BR81_TS1_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021865 (BR81_TS1_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021866 (BR81_TS1_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021867 (BR81_TS1_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021868 (BR81_TS1_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021869 (BR81_TS1_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021870 (BR81_TS1_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021871 (BR81_TS1_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021872 (BR81_TS1_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021873 (BR81_TS1_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021874 (BR81_TS1_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021875 (BR81_TS1_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021876 (BR81_TS1_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021877 (BR81_TS1_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021878 (BR81_TS1_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021881 (BR81_TS1_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021883 (BR81_TS1_TC25) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021884 (BR81_TS1_TC26) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021887 (BR81_TS2_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021889 (BR81_TS2_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021890 (BR81_TS2_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021891 (BR81_TS2_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021893 (BR81_TS2_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021894 (BR81_TS2_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021898 (BR81_TS2_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021899 (BR81_TS2_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021900 (BR81_TS2_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021901 (BR81_TS2_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021902 (BR81_TS2_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021903 (BR81_TS2_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021904 (BR81_TS2_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021905 (BR81_TS2_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021906 (BR81_TS2_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021907 (BR81_TS2_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021908 (BR81_TS2_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021909 (BR81_TS2_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021910 (BR81_TS2_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021911 (BR81_TS2_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021913 (BR81_TS2_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021914 (BR81_TS2_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021916 (BR81_TS2_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021917 (BR81_TS3_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021919 (BR81_TS3_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021920 (BR81_TS3_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021921 (BR81_TS3_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021923 (BR81_TS3_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021924 (BR81_TS3_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021928 (BR81_TS3_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021929 (BR81_TS3_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021930 (BR81_TS3_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021931 (BR81_TS3_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021932 (BR81_TS3_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021933 (BR81_TS3_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021934 (BR81_TS3_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021935 (BR81_TS3_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021936 (BR81_TS3_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021937 (BR81_TS3_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021938 (BR81_TS3_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021939 (BR81_TS3_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021940 (BR81_TS3_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021941 (BR81_TS3_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021942 (BR81_TS3_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021944 (BR81_TS3_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021945 (BR81_TS3_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021947 (BR81_TS3_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021948 (BR81_TS4_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021950 (BR81_TS4_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021951 (BR81_TS4_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021952 (BR81_TS4_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021954 (BR81_TS4_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021955 (BR81_TS4_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021959 (BR81_TS4_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021960 (BR81_TS4_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021961 (BR81_TS4_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021962 (BR81_TS4_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021963 (BR81_TS4_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021964 (BR81_TS4_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021965 (BR81_TS4_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021966 (BR81_TS4_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021967 (BR81_TS4_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021968 (BR81_TS4_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021969 (BR81_TS4_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021970 (BR81_TS4_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021971 (BR81_TS4_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021972 (BR81_TS4_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021974 (BR81_TS4_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021975 (BR81_TS4_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021977 (BR81_TS4_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-021851** (BR81_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>))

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
      "AccountNumber": "908396107599073867130342",
      "CardDiscretionaryBlockData": "331690546226555873495299521343605048445886007048853",
      "EncryptedPINBlockData": "C233D08C4802EA86FA1274BF0CC344535E34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218511",
      "ApprovalNumber": "K3HTEO",  // ❌ ACTUAL "K3HTEO" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3856872342",
      "JobNumber": "7126782483",
      "DriverIdentificationNumber": "6750607043",
      "FleetEmployeeNumber": "2440060693",
      "License": "8989027902",
      "JobID": "004866527775",
      "Department": "762247472698",
      "CustomerData": "270461786437",
      "UserID": "933479308517",
      "VehicleID": "69254797",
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `K3HTEO` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 100 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>053K9V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021878</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>06524L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021869</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0QKBE1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021907</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1PSEUY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021906</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2YMADQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021904</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>44OYPC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021911</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5L6WHT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021868</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5Q3LCZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021873 (step 3)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5RRKKZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021903</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6B824D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021937 (step 3)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6SABJU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021938</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7QGRLD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021971</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>89SPOC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021932</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>96NZNE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021872</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9C2VZ7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021902</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9KX555</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021875</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9OVYAW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021970</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AR56DB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021870</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AU497E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021967 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C53CD7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021972</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C7TR14</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021933</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CFKVUG</code></td><td>(not populated on an original Purchase request)</td><td>13</td><td>TC-021917, TC-021919, TC-021920, TC-021921, TC-021923, TC-021924, TC-021928, TC-021929, TC-021930, TC-021931, TC-021944, TC-021945, TC-021947</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F1J6TQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021942</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FBFCQB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021935</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FL1GBU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021910</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G18MRM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021966</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G9JG6T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021908</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HQZH4X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021963</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J8E9AG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021936</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K26POE</code></td><td>(not populated on an original Purchase request)</td><td>12</td><td>TC-021948, TC-021950, TC-021951, TC-021952, TC-021954, TC-021955, TC-021959, TC-021960, TC-021961, TC-021974, TC-021975, TC-021977</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K3HTEO</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-021851, TC-021853, TC-021854, TC-021855, TC-021857, TC-021858, TC-021862, TC-021863, TC-021864, TC-021865, TC-021866, TC-021867, TC-021881, TC-021883, TC-021884</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K6661V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021909</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K85LTX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021905</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LM9YAC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021874</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MGSFM9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021937</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N1LBEH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021876</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N5PAVT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021967</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NRDQPM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021969</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OHKBWR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021941</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OPQQ6J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021962</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QF6RW4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021968</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R7KLSU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021940</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T4OJZT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021871</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T4XIFA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021906 (step 3)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TBX8GE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021901</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TIISGL</code></td><td>(not populated on an original Purchase request)</td><td>12</td><td>TC-021887, TC-021889, TC-021890, TC-021891, TC-021893, TC-021894, TC-021898, TC-021899, TC-021900, TC-021913, TC-021914, TC-021916</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TPQJ05</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021873</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VQ892B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021939</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WB1NR8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021877</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WWBIBE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021934</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X83RNY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021964</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YESP0C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021965</td></tr></tbody></table>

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

**36 test cases · 36 test data files** (36 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 36 · `needs_client_input` 36 · `requires_review` 36 · `blocked_verification` 36<br>**Example:** **TC-021876**<br>**Test case IDs:** TC-021876..TC-021878, TC-021909..TC-021911, TC-021940..TC-021942, TC-021970..TC-021972, TC-021987..TC-021989, TC-022001..TC-022003, TC-022015..TC-022017, TC-022029..TC-022031, TC-022036..TC-022037, TC-022041..TC-022042, TC-022046..TC-022047, TC-022051..TC-022052, TC-022055, TC-022058, TC-022061, TC-022064<br>

<details><summary>All 36 test cases (ID - name)</summary>

• **TC-021876** (BR81_TS1_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021877 (BR81_TS1_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021878 (BR81_TS1_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021909 (BR81_TS2_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021910 (BR81_TS2_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021911 (BR81_TS2_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021940 (BR81_TS3_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021941 (BR81_TS3_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021942 (BR81_TS3_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021970 (BR81_TS4_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021971 (BR81_TS4_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021972 (BR81_TS4_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021987 (BR81_TS5_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021988 (BR81_TS5_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021989 (BR81_TS5_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-022001 (BR81_TS6_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022002 (BR81_TS6_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022003 (BR81_TS6_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022015 (BR81_TS7_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022016 (BR81_TS7_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022017 (BR81_TS7_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022029 (BR81_TS8_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022030 (BR81_TS8_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022031 (BR81_TS8_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022036 (BR81_TS9_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022037 (BR81_TS9_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022041 (BR81_TS10_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022042 (BR81_TS10_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022046 (BR81_TS11_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022047 (BR81_TS11_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022051 (BR81_TS12_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022052 (BR81_TS12_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022055 (BR81_TS13_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022058 (BR81_TS14_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022061 (BR81_TS15_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022064 (BR81_TS16_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-021876** (BR81_TS1_TC21) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021876.step1.purchase.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021876.step1.purchase.json>))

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
      "AccountNumber": "282550409071547974831148",
      "CardDiscretionaryBlockData": "607432439596590589909390889806582171855023583001631",
      "EncryptedPINBlockData": "61F1F3407DD58812E69C40F5602D64B5361C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218761",
      "ApprovalNumber": "N1LBEH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "6525234582",
      "JobNumber": "7115226171",
      "DriverIdentificationNumber": "7392134680",
      "FleetEmployeeNumber": "5094766001",
      "License": "7020483803",
      "JobID": "851147605504",
      "Department": "742218037872",
      "CustomerData": "721317767124",
      "UserID": "412143895480",
      "VehicleID": "98907654",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-021876.step2.reversal.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021876.step2.reversal.json>))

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
      "AccountNumber": "282550409071547974831148",
      "CardDiscretionaryBlockData": "607432439596590589909390889806582171855023583001631",
      "EncryptedPINBlockData": "9F55A177DE58AEF69C79E45C769A70610492",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218761",
      "ApprovalNumber": "SZUEKS",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1363517753",
      "JobNumber": "8505751437",
      "DriverIdentificationNumber": "2580329009",
      "FleetEmployeeNumber": "6184967255",
      "License": "4519111159",
      "JobID": "028596235701",
      "Department": "852831048974",
      "CustomerData": "535261604010",
      "UserID": "426286310961",
      "VehicleID": "37581046",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-021876.step3.totals.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021876.step3.totals.json>))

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
      "HardwareVersion": "I4BVIXNQ",
      "SoftwareVersion": "MV32Z6AH",
      "FirmwareVersion": "Q4OIVMKW",
      "SequenceNumber": "218762",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-021876.step3.totals.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021876.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 36 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>36</td><td>TC-021876 (step 3), TC-021877 (step 3), TC-021878 (step 2), TC-021909 (step 3), TC-021910 (step 3), TC-021911 (step 2), TC-021940 (step 3), TC-021941 (step 3), TC-021942 (step 2), TC-021970 (step 3), TC-021971 (step 3), TC-021972 (step 2), TC-021987 (step 3), TC-021988 (step 3), TC-021989 (step 2), TC-022001 (step 3), TC-022002 (step 3), TC-022003 (step 2), TC-022015 (step 3), TC-022016 (step 3), TC-022017 (step 2), TC-022029 (step 3), TC-022030 (step 3), TC-022031 (step 2), TC-022036 (step 3), TC-022037 (step 2), TC-022041 (step 3), TC-022042 (step 2), TC-022046 (step 3), TC-022047 (step 2), TC-022051 (step 3), TC-022052 (step 2), TC-022055 (step 2), TC-022058 (step 2), TC-022061 (step 2), TC-022064 (step 2)</td></tr></tbody></table>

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 12 · `requires_review` 12 · `blocked_verification` 12<br>**Example:** **TC-021870**<br>**Test case IDs:** TC-021870..TC-021872, TC-021903..TC-021905, TC-021934..TC-021936, TC-021964..TC-021966<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-021870** (BR81_TS1_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021871 (BR81_TS1_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021872 (BR81_TS1_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021903 (BR81_TS2_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021904 (BR81_TS2_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021905 (BR81_TS2_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021934 (BR81_TS3_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021935 (BR81_TS3_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021936 (BR81_TS3_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021964 (BR81_TS4_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021965 (BR81_TS4_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021966 (BR81_TS4_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-021870** (BR81_TS1_TC15) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021870.step1.purchase.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021870.step1.purchase.json>))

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
      "AccountNumber": "282968342163996588941453",
      "CardDiscretionaryBlockData": "586519255834979992139252486693165074946997509623310",
      "EncryptedPINBlockData": "7B40AD195A32C5588C22965F1E53CBC02DAE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218701",
      "ApprovalNumber": "AR56DB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5861708020",
      "JobNumber": "7721184729",
      "DriverIdentificationNumber": "3526533264",
      "FleetEmployeeNumber": "7074004248",
      "License": "0294950461",
      "JobID": "182215295170",
      "Department": "329622188883",
      "CustomerData": "677383189397",
      "UserID": "519571379143",
      "VehicleID": "47997354",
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

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-021870.step2.void.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021870.step2.void.json>))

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
      "AccountNumber": "282968342163996588941453",
      "CardDiscretionaryBlockData": "586519255834979992139252486693165074946997509623310",
      "EncryptedPINBlockData": "97212D8BE699C7865F6305BE21FBF475E3B4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218701",
      "ApprovalNumber": "69EECL",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7947855886",
      "JobNumber": "8010517177",
      "DriverIdentificationNumber": "6584425835",
      "FleetEmployeeNumber": "7587060280",
      "License": "9531825177",
      "JobID": "670764806676",
      "Department": "506144382788",
      "CustomerData": "133274612362",
      "UserID": "059172634484",
      "VehicleID": "70664961",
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-021870.step2.void.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021870.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>12</td><td>TC-021870 (step 2), TC-021871 (step 2), TC-021872 (step 2), TC-021903 (step 2), TC-021904 (step 2), TC-021905 (step 2), TC-021934 (step 2), TC-021935 (step 2), TC-021936 (step 2), TC-021964 (step 2), TC-021965 (step 2), TC-021966 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4 · `blocked_verification` 4<br>**Example:** **TC-021883**<br>**Test case IDs:** TC-021883, TC-021916, TC-021947, TC-021977<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021883** (BR81_TS1_TC25) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021916 (BR81_TS2_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021947 (BR81_TS3_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021977 (BR81_TS4_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-021883** (BR81_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021883.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021883.json>))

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
      "AccountNumber": "908396107599073867130342",
      "CardDiscretionaryBlockData": "331690546226555873495299521343605048445886007048853",
      "EncryptedPINBlockData": "C233D08C4802EA86FA1274BF0CC344535E34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218831",
      "ApprovalNumber": "K3HTEO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3856872342",
      "JobNumber": "7126782483",
      "DriverIdentificationNumber": "6750607043",
      "FleetEmployeeNumber": "2440060693",
      "License": "8989027902",
      "JobID": "004866527775",
      "Department": "762247472698",
      "CustomerData": "270461786437",
      "UserID": "933479308517",
      "VehicleID": "69254797",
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
          "VariableInformation": "1119"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-021883.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021883.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-021883, TC-021916, TC-021947, TC-021977</td></tr></tbody></table>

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

**47 test cases · 0 test data files** (47 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 47 · `needs_client_input` 47 · `requires_review` 47 · `blocked_verification` 47<br>**Example:** **TC-021978**<br>**Test case IDs:** TC-021884..TC-021886, TC-021978..TC-021985, TC-021987..TC-021989, TC-021992..TC-021999, TC-022001..TC-022003, TC-022006..TC-022013, TC-022015..TC-022017, TC-022020..TC-022027, TC-022029..TC-022031<br>

<details><summary>All 47 test cases (ID - name)</summary>

• TC-021884 (BR81_TS1_TC26) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021885 (BR81_TS1_TC27) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021886 (BR81_TS1_TC28) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• **TC-021978** (BR81_TS5_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021979 (BR81_TS5_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021980 (BR81_TS5_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021981 (BR81_TS5_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021982 (BR81_TS5_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021983 (BR81_TS5_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021984 (BR81_TS5_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021985 (BR81_TS5_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021987 (BR81_TS5_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021988 (BR81_TS5_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021989 (BR81_TS5_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021992 (BR81_TS6_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021993 (BR81_TS6_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021994 (BR81_TS6_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021995 (BR81_TS6_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021996 (BR81_TS6_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021997 (BR81_TS6_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021998 (BR81_TS6_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021999 (BR81_TS6_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022001 (BR81_TS6_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022002 (BR81_TS6_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022003 (BR81_TS6_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022006 (BR81_TS7_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-022007 (BR81_TS7_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022008 (BR81_TS7_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022009 (BR81_TS7_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022010 (BR81_TS7_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022011 (BR81_TS7_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022012 (BR81_TS7_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022013 (BR81_TS7_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022015 (BR81_TS7_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022016 (BR81_TS7_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022017 (BR81_TS7_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022020 (BR81_TS8_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-022021 (BR81_TS8_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022022 (BR81_TS8_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022023 (BR81_TS8_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022024 (BR81_TS8_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022025 (BR81_TS8_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022026 (BR81_TS8_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022027 (BR81_TS8_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022029 (BR81_TS8_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022030 (BR81_TS8_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022031 (BR81_TS8_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-021978** (BR81_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-021978.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021978.json>))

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
      "AccountNumber": "544199611063336549386215",
      "CardDiscretionaryBlockData": "655097702747595300535965320472956441512693081741351",
      "EncryptedPINBlockData": "0BCA733831F60B3B22091A66CD4FE2B7B8C3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "219781",
      "ApprovalNumber": "G33OK9",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9402769301",
      "JobNumber": "4964990316",
      "DriverIdentificationNumber": "8960152314",
      "FleetEmployeeNumber": "4441799080",
      "License": "7531519498",
      "JobID": "105375820915",
      "Department": "975539602141",
      "CustomerData": "487838480090",
      "UserID": "204137560673",
      "VehicleID": "80468343",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/kentucky_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 55 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>44</td><td>TC-021978, TC-021979, TC-021980, TC-021981, TC-021982, TC-021983, TC-021984, TC-021985, TC-021987, TC-021988, TC-021989, TC-021992, TC-021993, TC-021994, TC-021995, TC-021996, TC-021997, TC-021998, TC-021999, TC-022001, TC-022002, TC-022003, TC-022006, TC-022007, TC-022008, TC-022009, TC-022010, TC-022011, TC-022012, TC-022013, TC-022015, TC-022016, TC-022017, TC-022020, TC-022021, TC-022022, TC-022023, TC-022024, TC-022025, TC-022026, TC-022027, TC-022029, TC-022030, TC-022031</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-021884</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-021886</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-021885</td></tr><tr><td>5</td><td><code>/tx_legs/1/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>8</td><td>TC-021980, TC-021987, TC-021994, TC-022001, TC-022008, TC-022015, TC-022022, TC-022029</td></tr></tbody></table>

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

**183 test cases · 283 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 183 · `requires_review` 183 · `blocked_verification` 183<br>**Example:** **TC-021851**<br>**Test case IDs:** TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916..TC-021917, TC-021919..TC-021921, TC-021923..TC-021924, TC-021928..TC-021942, TC-021944..TC-021945, TC-021947..TC-021948, TC-021950..TC-021952, TC-021954..TC-021955, TC-021959..TC-021972, TC-021974..TC-021975, TC-021977..TC-021990, TC-021992..TC-022037, TC-022039..TC-022055, TC-022057..TC-022065<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-021851** (BR81_TS1_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021853 (BR81_TS1_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021854 (BR81_TS1_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021855 (BR81_TS1_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021857 (BR81_TS1_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021858 (BR81_TS1_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021862 (BR81_TS1_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021863 (BR81_TS1_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021864 (BR81_TS1_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021865 (BR81_TS1_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021866 (BR81_TS1_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021867 (BR81_TS1_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021868 (BR81_TS1_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021869 (BR81_TS1_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-021870 (BR81_TS1_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021871 (BR81_TS1_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-021872 (BR81_TS1_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021873 (BR81_TS1_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-021874 (BR81_TS1_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-021875 (BR81_TS1_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-021876 (BR81_TS1_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021877 (BR81_TS1_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021878 (BR81_TS1_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021881 (BR81_TS1_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021883 (BR81_TS1_TC25) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021884 (BR81_TS1_TC26) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021885 (BR81_TS1_TC27) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021886 (BR81_TS1_TC28) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021887 (BR81_TS2_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021889 (BR81_TS2_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021890 (BR81_TS2_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021891 (BR81_TS2_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021893 (BR81_TS2_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021894 (BR81_TS2_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021898 (BR81_TS2_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021899 (BR81_TS2_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021900 (BR81_TS2_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021901 (BR81_TS2_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021902 (BR81_TS2_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021903 (BR81_TS2_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021904 (BR81_TS2_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021905 (BR81_TS2_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021906 (BR81_TS2_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021907 (BR81_TS2_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021908 (BR81_TS2_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021909 (BR81_TS2_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021910 (BR81_TS2_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021911 (BR81_TS2_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021913 (BR81_TS2_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021914 (BR81_TS2_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021916 (BR81_TS2_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021917 (BR81_TS3_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021919 (BR81_TS3_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021920 (BR81_TS3_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021921 (BR81_TS3_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021923 (BR81_TS3_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021924 (BR81_TS3_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021928 (BR81_TS3_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021929 (BR81_TS3_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021930 (BR81_TS3_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021931 (BR81_TS3_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021932 (BR81_TS3_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021933 (BR81_TS3_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021934 (BR81_TS3_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021935 (BR81_TS3_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021936 (BR81_TS3_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021937 (BR81_TS3_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021938 (BR81_TS3_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021939 (BR81_TS3_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021940 (BR81_TS3_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021941 (BR81_TS3_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021942 (BR81_TS3_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021944 (BR81_TS3_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021945 (BR81_TS3_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021947 (BR81_TS3_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021948 (BR81_TS4_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021950 (BR81_TS4_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021951 (BR81_TS4_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021952 (BR81_TS4_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021954 (BR81_TS4_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021955 (BR81_TS4_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021959 (BR81_TS4_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021960 (BR81_TS4_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021961 (BR81_TS4_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021962 (BR81_TS4_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021963 (BR81_TS4_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-021964 (BR81_TS4_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021965 (BR81_TS4_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-021966 (BR81_TS4_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021967 (BR81_TS4_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-021968 (BR81_TS4_TC16) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-021969 (BR81_TS4_TC17) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-021970 (BR81_TS4_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021971 (BR81_TS4_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021972 (BR81_TS4_TC20) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021974 (BR81_TS4_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021975 (BR81_TS4_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021977 (BR81_TS4_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021978 (BR81_TS5_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021979 (BR81_TS5_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021980 (BR81_TS5_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021981 (BR81_TS5_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021982 (BR81_TS5_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021983 (BR81_TS5_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021984 (BR81_TS5_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021985 (BR81_TS5_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021986 (BR81_TS5_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021987 (BR81_TS5_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021988 (BR81_TS5_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021989 (BR81_TS5_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021990 (BR81_TS5_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021992 (BR81_TS6_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021993 (BR81_TS6_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021994 (BR81_TS6_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021995 (BR81_TS6_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021996 (BR81_TS6_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021997 (BR81_TS6_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021998 (BR81_TS6_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021999 (BR81_TS6_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022000 (BR81_TS6_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022001 (BR81_TS6_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022002 (BR81_TS6_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022003 (BR81_TS6_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022004 (BR81_TS6_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022005 (BR81_TS6_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022006 (BR81_TS7_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-022007 (BR81_TS7_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022008 (BR81_TS7_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022009 (BR81_TS7_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022010 (BR81_TS7_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022011 (BR81_TS7_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022012 (BR81_TS7_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022013 (BR81_TS7_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022014 (BR81_TS7_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022015 (BR81_TS7_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022016 (BR81_TS7_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022017 (BR81_TS7_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022018 (BR81_TS7_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022019 (BR81_TS7_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022020 (BR81_TS8_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-022021 (BR81_TS8_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022022 (BR81_TS8_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022023 (BR81_TS8_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022024 (BR81_TS8_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022025 (BR81_TS8_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022026 (BR81_TS8_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022027 (BR81_TS8_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022028 (BR81_TS8_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022029 (BR81_TS8_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022030 (BR81_TS8_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022031 (BR81_TS8_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022032 (BR81_TS8_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022033 (BR81_TS8_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022034 (BR81_TS9_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022035 (BR81_TS9_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022036 (BR81_TS9_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022037 (BR81_TS9_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022039 (BR81_TS10_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022040 (BR81_TS10_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022041 (BR81_TS10_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022042 (BR81_TS10_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022043 (BR81_TS10_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022044 (BR81_TS11_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022045 (BR81_TS11_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022046 (BR81_TS11_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022047 (BR81_TS11_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022048 (BR81_TS11_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022049 (BR81_TS12_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022050 (BR81_TS12_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022051 (BR81_TS12_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022052 (BR81_TS12_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022053 (BR81_TS12_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022054 (BR81_TS13_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-022055 (BR81_TS13_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022057 (BR81_TS14_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-022058 (BR81_TS14_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022059 (BR81_TS14_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-022060 (BR81_TS15_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-022061 (BR81_TS15_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022062 (BR81_TS15_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-022063 (BR81_TS16_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-022064 (BR81_TS16_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022065 (BR81_TS16_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-021851** (BR81_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>))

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
      "AccountNumber": "908396107599073867130342",
      "CardDiscretionaryBlockData": "331690546226555873495299521343605048445886007048853",
      "EncryptedPINBlockData": "C233D08C4802EA86FA1274BF0CC344535E34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218511",
      "ApprovalNumber": "K3HTEO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3856872342",
      "JobNumber": "7126782483",
      "DriverIdentificationNumber": "6750607043",
      "FleetEmployeeNumber": "2440060693",
      "License": "8989027902",
      "JobID": "004866527775",
      "Department": "762247472698",
      "CustomerData": "270461786437",
      "UserID": "933479308517",
      "VehicleID": "69254797",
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

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-021851.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021851.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 283 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>264</td><td>TC-021851, TC-021853, TC-021854, TC-021855, TC-021857, TC-021858, TC-021862, TC-021863, TC-021864, TC-021865, TC-021866, TC-021867, TC-021868, TC-021868 (step 2), TC-021869, TC-021869 (step 2), TC-021870, TC-021871, TC-021872, TC-021873, TC-021873 (step 2), TC-021873 (step 3), TC-021874, TC-021874 (step 2), TC-021875, TC-021875 (step 2), TC-021875 (step 3), TC-021875 (step 4), TC-021876, TC-021876 (step 2), TC-021877, TC-021877 (step 2), TC-021878, TC-021881, TC-021883, TC-021884, TC-021885, TC-021886, TC-021887, TC-021889, TC-021890, TC-021891, TC-021893, TC-021894, TC-021898, TC-021899, TC-021900, TC-021901, TC-021901 (step 2), TC-021902, TC-021902 (step 2), TC-021903, TC-021904, TC-021905, TC-021906, TC-021906 (step 2), TC-021906 (step 3), TC-021907, TC-021907 (step 2), TC-021908, TC-021908 (step 2), TC-021908 (step 3), TC-021908 (step 4), TC-021909, TC-021909 (step 2), TC-021910, TC-021910 (step 2), TC-021911, TC-021913, TC-021914, TC-021916, TC-021917, TC-021919, TC-021920, TC-021921, TC-021923, TC-021924, TC-021928, TC-021929, TC-021930, TC-021931, TC-021932, TC-021932 (step 2), TC-021933, TC-021933 (step 2), TC-021934, TC-021935, TC-021936, TC-021937, TC-021937 (step 2), TC-021937 (step 3), TC-021938, TC-021938 (step 2), TC-021939, TC-021939 (step 2), TC-021939 (step 3), TC-021939 (step 4), TC-021940, TC-021940 (step 2), TC-021941, TC-021941 (step 2), TC-021942, TC-021944, TC-021945, TC-021947, TC-021948, TC-021950, TC-021951, TC-021952, TC-021954, TC-021955, TC-021959, TC-021960, TC-021961, TC-021962, TC-021962 (step 2), TC-021963, TC-021963 (step 2), TC-021964, TC-021965, TC-021966, TC-021967, TC-021967 (step 2), TC-021967 (step 3), TC-021968, TC-021968 (step 2), TC-021969, TC-021969 (step 2), TC-021969 (step 3), TC-021969 (step 4), TC-021970, TC-021970 (step 2), TC-021971, TC-021971 (step 2), TC-021972, TC-021974, TC-021975, TC-021977, TC-021978, TC-021979, TC-021980, TC-021980 (step 2), TC-021981, TC-021981 (step 2), TC-021982, TC-021982 (step 2), TC-021982 (step 3), TC-021983, TC-021983 (step 2), TC-021983 (step 3), TC-021984, TC-021985, TC-021986, TC-021986 (step 2), TC-021986 (step 3), TC-021987, TC-021987 (step 2), TC-021988, TC-021988 (step 2), TC-021989, TC-021990, TC-021990 (step 2), TC-021992, TC-021993, TC-021994, TC-021994 (step 2), TC-021995, TC-021995 (step 2), TC-021996, TC-021996 (step 2), TC-021996 (step 3), TC-021997, TC-021997 (step 2), TC-021997 (step 3), TC-021998, TC-021999, TC-022000, TC-022000 (step 2), TC-022000 (step 3), TC-022001, TC-022001 (step 2), TC-022002, TC-022002 (step 2), TC-022003, TC-022004, TC-022004 (step 2), TC-022005, TC-022006, TC-022007, TC-022008, TC-022008 (step 2), TC-022009, TC-022009 (step 2), TC-022010, TC-022010 (step 2), TC-022010 (step 3), TC-022011, TC-022011 (step 2), TC-022011 (step 3), TC-022012, TC-022013, TC-022014, TC-022014 (step 2), TC-022014 (step 3), TC-022015, TC-022015 (step 2), TC-022016, TC-022016 (step 2), TC-022017, TC-022018, TC-022018 (step 2), TC-022019, TC-022020, TC-022021, TC-022022, TC-022022 (step 2), TC-022023, TC-022023 (step 2), TC-022024, TC-022024 (step 2), TC-022024 (step 3), TC-022025, TC-022025 (step 2), TC-022025 (step 3), TC-022026, TC-022027, TC-022028, TC-022028 (step 2), TC-022028 (step 3), TC-022029, TC-022029 (step 2), TC-022030, TC-022030 (step 2), TC-022031, TC-022032, TC-022032 (step 2), TC-022033, TC-022034, TC-022035, TC-022035 (step 2), TC-022036, TC-022036 (step 2), TC-022037, TC-022039, TC-022040, TC-022040 (step 2), TC-022041, TC-022041 (step 2), TC-022042, TC-022043, TC-022044, TC-022045, TC-022045 (step 2), TC-022046, TC-022046 (step 2), TC-022047, TC-022048, TC-022049, TC-022050, TC-022050 (step 2), TC-022051, TC-022051 (step 2), TC-022052, TC-022053</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>4</td><td>TC-021984 (step 2), TC-021998 (step 2), TC-022012 (step 2), TC-022026 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>4</code></td><td>1</td><td>11</td><td>TC-022054, TC-022055, TC-022057, TC-022058, TC-022059, TC-022060, TC-022061, TC-022062, TC-022063, TC-022064, TC-022065</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>4</td><td>TC-021985 (step 2), TC-021999 (step 2), TC-022013 (step 2), TC-022027 (step 2)</td></tr></tbody></table>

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

**100 test cases · 128 test data files** (83 positive / 17 negative)<br>**DEV status of these test cases:** `pending_sme` 100 · `needs_client_input` 100 · `requires_review` 100 · `blocked_verification` 100<br>**Example:** **TC-021978**<br>**Test case IDs:** TC-021868, TC-021870, TC-021876, TC-021884..TC-021886, TC-021901, TC-021903, TC-021909, TC-021932, TC-021934, TC-021940, TC-021962, TC-021964, TC-021970, TC-021978..TC-021990, TC-021992..TC-022037, TC-022039..TC-022055, TC-022057..TC-022065<br>

<details><summary>All 100 test cases (ID - name)</summary>

• TC-021868 (BR81_TS1_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021870 (BR81_TS1_TC15) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021876 (BR81_TS1_TC21) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021884 (BR81_TS1_TC26) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021885 (BR81_TS1_TC27) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021886 (BR81_TS1_TC28) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-021901 (BR81_TS2_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021903 (BR81_TS2_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021909 (BR81_TS2_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021932 (BR81_TS3_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021934 (BR81_TS3_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021940 (BR81_TS3_TC19) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021962 (BR81_TS4_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021964 (BR81_TS4_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021970 (BR81_TS4_TC18) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-021978** (BR81_TS5_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-021979 (BR81_TS5_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-021980 (BR81_TS5_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-021981 (BR81_TS5_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021982 (BR81_TS5_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021983 (BR81_TS5_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021984 (BR81_TS5_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021985 (BR81_TS5_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021986 (BR81_TS5_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-021987 (BR81_TS5_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-021988 (BR81_TS5_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021989 (BR81_TS5_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021990 (BR81_TS5_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021992 (BR81_TS6_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-021993 (BR81_TS6_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-021994 (BR81_TS6_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-021995 (BR81_TS6_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021996 (BR81_TS6_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021997 (BR81_TS6_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021998 (BR81_TS6_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021999 (BR81_TS6_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022000 (BR81_TS6_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022001 (BR81_TS6_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022002 (BR81_TS6_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022003 (BR81_TS6_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022004 (BR81_TS6_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022005 (BR81_TS6_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022006 (BR81_TS7_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-022007 (BR81_TS7_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022008 (BR81_TS7_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022009 (BR81_TS7_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022010 (BR81_TS7_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022011 (BR81_TS7_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022012 (BR81_TS7_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022013 (BR81_TS7_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022014 (BR81_TS7_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022015 (BR81_TS7_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022016 (BR81_TS7_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022017 (BR81_TS7_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022018 (BR81_TS7_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022019 (BR81_TS7_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022020 (BR81_TS8_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-022021 (BR81_TS8_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-022022 (BR81_TS8_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-022023 (BR81_TS8_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-022024 (BR81_TS8_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022025 (BR81_TS8_TC6) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-022026 (BR81_TS8_TC7) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-022027 (BR81_TS8_TC8) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-022028 (BR81_TS8_TC9) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-022029 (BR81_TS8_TC10) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022030 (BR81_TS8_TC11) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022031 (BR81_TS8_TC12) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022032 (BR81_TS8_TC13) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-022033 (BR81_TS8_TC14) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm)<br>• TC-022034 (BR81_TS9_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-022035 (BR81_TS9_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022036 (BR81_TS9_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022037 (BR81_TS9_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022039 (BR81_TS10_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022040 (BR81_TS10_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022041 (BR81_TS10_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022042 (BR81_TS10_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022043 (BR81_TS10_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022044 (BR81_TS11_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022045 (BR81_TS11_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022046 (BR81_TS11_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022047 (BR81_TS11_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022048 (BR81_TS11_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022049 (BR81_TS12_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-022050 (BR81_TS12_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022051 (BR81_TS12_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022052 (BR81_TS12_TC4) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022053 (BR81_TS12_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-022054 (BR81_TS13_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-022055 (BR81_TS13_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-022057 (BR81_TS14_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-022058 (BR81_TS14_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022059 (BR81_TS14_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-022060 (BR81_TS15_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-022061 (BR81_TS15_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022062 (BR81_TS15_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-022063 (BR81_TS16_TC1) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-022064 (BR81_TS16_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022065 (BR81_TS16_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-021978** (BR81_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-021978.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021978.json>))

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
      "AccountNumber": "544199611063336549386215",
      "CardDiscretionaryBlockData": "655097702747595300535965320472956441512693081741351",
      "EncryptedPINBlockData": "0BCA733831F60B3B22091A66CD4FE2B7B8C3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "219781",
      "ApprovalNumber": "G33OK9",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9402769301",
      "JobNumber": "4964990316",
      "DriverIdentificationNumber": "8960152314",
      "FleetEmployeeNumber": "4441799080",
      "License": "7531519498",
      "JobID": "105375820915",
      "Department": "975539602141",
      "CustomerData": "487838480090",
      "UserID": "204137560673",
      "VehicleID": "80468343",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-021978.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021978.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 128 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>128</td><td>TC-021868 (step 2), TC-021870 (step 2), TC-021876 (step 2), TC-021884, TC-021885, TC-021886, TC-021901 (step 2), TC-021903 (step 2), TC-021909 (step 2), TC-021932 (step 2), TC-021934 (step 2), TC-021940 (step 2), TC-021962 (step 2), TC-021964 (step 2), TC-021970 (step 2), TC-021978, TC-021979, TC-021980, TC-021980 (step 2), TC-021981, TC-021982, TC-021982 (step 3), TC-021983, TC-021984, TC-021985, TC-021986, TC-021986 (step 2), TC-021986 (step 3), TC-021987, TC-021987 (step 2), TC-021988, TC-021989, TC-021990, TC-021992, TC-021993, TC-021994, TC-021994 (step 2), TC-021995, TC-021996, TC-021996 (step 3), TC-021997, TC-021998, TC-021999, TC-022000, TC-022000 (step 2), TC-022000 (step 3), TC-022001, TC-022001 (step 2), TC-022002, TC-022003, TC-022004, TC-022005, TC-022006, TC-022007, TC-022008, TC-022008 (step 2), TC-022009, TC-022010, TC-022010 (step 3), TC-022011, TC-022012, TC-022013, TC-022014, TC-022014 (step 2), TC-022014 (step 3), TC-022015, TC-022015 (step 2), TC-022016, TC-022017, TC-022018, TC-022019, TC-022020, TC-022021, TC-022022, TC-022022 (step 2), TC-022023, TC-022024, TC-022024 (step 3), TC-022025, TC-022026, TC-022027, TC-022028, TC-022028 (step 2), TC-022028 (step 3), TC-022029, TC-022029 (step 2), TC-022030, TC-022031, TC-022032, TC-022033, TC-022034, TC-022035, TC-022035 (step 2), TC-022036, TC-022036 (step 2), TC-022037, TC-022039, TC-022040, TC-022040 (step 2), TC-022041, TC-022041 (step 2), TC-022042, TC-022043, TC-022044, TC-022045, TC-022045 (step 2), TC-022046, TC-022046 (step 2), TC-022047, TC-022048, TC-022049, TC-022050, TC-022050 (step 2), TC-022051, TC-022051 (step 2), TC-022052, TC-022053, TC-022054, TC-022055, TC-022057, TC-022058, TC-022059, TC-022060, TC-022061, TC-022062, TC-022063, TC-022064, TC-022065</td></tr></tbody></table>

</details>

---

## Defect 10: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4 · `blocked_verification` 4<br>**Example:** **TC-021881**<br>**Test case IDs:** TC-021881, TC-021914, TC-021945, TC-021975<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-021881** (BR81_TS1_TC24) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021914 (BR81_TS2_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021945 (BR81_TS3_TC23) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021975 (BR81_TS4_TC22) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-021881** (BR81_TS1_TC24) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021881.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021881.json>))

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
      "AccountNumber": "908396107599073867130342",
      "CardDiscretionaryBlockData": "331690546226555873495299521343605048445886007048853",
      "EncryptedPINBlockData": "C233D08C4802EA86FA1274BF0CC344535E34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218811",
      "ApprovalNumber": "K3HTEO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3856872342",
      "JobNumber": "7126782483",
      "DriverIdentificationNumber": "6750607043",
      "FleetEmployeeNumber": "2440060693",
      "License": "8989027902",
      "JobID": "004866527775",
      "Department": "762247472698",
      "CustomerData": "270461786437",
      "UserID": "933479308517",
      "VehicleID": "69254797",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-021881.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021881.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-021881, TC-021914, TC-021945, TC-021975</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3 · `blocked_verification` 3<br>**Example:** **TC-021857**<br>**Test case IDs:** TC-021857, TC-021893, TC-021923<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-021857** (BR81_TS1_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021893 (BR81_TS2_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021923 (BR81_TS3_TC5) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-021857** (BR81_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021857.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021857.json>))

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
      "AccountNumber": "908396107599073867130342",
      "CardDiscretionaryBlockData": "331690546226555873495299521343605048445886007048853",
      "EncryptedPINBlockData": "C233D08C4802EA86FA1274BF0CC344535E34",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "218571",
      "ApprovalNumber": "K3HTEO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3856872342",
      "JobNumber": "7126782483",
      "DriverIdentificationNumber": "6750607043",
      "FleetEmployeeNumber": "2440060693",
      "License": "8989027902",
      "JobID": "004866527775",
      "Department": "762247472698",
      "CustomerData": "270461786437",
      "UserID": "933479308517",
      "VehicleID": "69254797",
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
          "VariableInformation": "78213770"  // ❌ ACTUAL "78213770" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `78213770` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '78213770' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-021857.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-021857.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>09183901</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021923</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>41129484</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021893</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>78213770</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021857</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8 · `blocked_verification` 8<br>**Example:** **TC-022035**<br>**Test case IDs:** TC-022035..TC-022036, TC-022040..TC-022041, TC-022045..TC-022046, TC-022050..TC-022051<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-022035** (BR81_TS9_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-022036 (BR81_TS9_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-022040 (BR81_TS10_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022041 (BR81_TS10_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022045 (BR81_TS11_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022046 (BR81_TS11_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-022050 (BR81_TS12_TC2) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-022051 (BR81_TS12_TC3) - BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-022035** (BR81_TS9_TC2) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-022035.step1.return.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-022035.step1.return.json>))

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
      "AccountNumber": "982419995675214168289109",
      "CardDiscretionaryBlockData": "078458934384477267060982064286243242628706606163812",
      "EncryptedPINBlockData": "E81759FC631548EB8E5002ACE7954D0A6530",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "220351",
      "ApprovalNumber": "5GGR0S",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5055190519",
      "JobNumber": "0472477223",
      "DriverIdentificationNumber": "2657773114",
      "FleetEmployeeNumber": "5293348686",
      "License": "0626783061",
      "JobID": "958188387089",
      "Department": "105079352664",
      "CustomerData": "386426929838",
      "UserID": "051308965320",
      "VehicleID": "96796837",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-022035.step2.void-return.json](<../../../Full-run-11_Dec/kentucky_ebt/test_data/TD-TC-022035.step2.void-return.json>))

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
      "AccountNumber": "982419995675214168289109",
      "CardDiscretionaryBlockData": "078458934384477267060982064286243242628706606163812",
      "EncryptedPINBlockData": "CEC39BF2981F7B8F9D212A9DCA36E8D629C8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "220351",
      "ApprovalNumber": "CCJJXV",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5242169726",
      "JobNumber": "3760374409",
      "DriverIdentificationNumber": "6602989680",
      "FleetEmployeeNumber": "9807802233",
      "License": "8756420679",
      "JobID": "432105126089",
      "Department": "245270353846",
      "CustomerData": "884085205469",
      "UserID": "049633193369",
      "VehicleID": "52355281",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/kentucky_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-022035 (step 2), TC-022036 (step 2), TC-022040 (step 2), TC-022041 (step 2), TC-022045 (step 2), TC-022046 (step 2), TC-022050 (step 2), TC-022051 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 19 candidate(s) not reported: intended violation of a negative test class<br>• 12 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011540Z` · 2026-12-13 01:15 UTC
